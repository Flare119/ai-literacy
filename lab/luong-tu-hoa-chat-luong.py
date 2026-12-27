"""Nén model rồi thì việc nó làm kém đi bao nhiêu? Đo trên whisper-large-v3-turbo, model có bản gốc 16 bit sẵn trên máy.
30 câu tiếng Việt do giọng máy Linh của macOS đọc. Nén mọi ma trận của các lớp Linear theo công thức đối xứng trong bài; bảng từ và lớp tích chập để nguyên.
Đo: tỉ lệ sai chữ khi chép lời (WER), perplexity trên câu chuẩn, KL so với bản gốc ở từng token.
Chạy: ../../tools/flux-local/.venv/bin/python lab/luong-tu-hoa-chat-luong.py"""
import json,os,re,subprocess,tempfile,time,wave,unicodedata,numpy as np,torch
from transformers import WhisperForConditionalGeneration,WhisperProcessor
os.environ["HF_HUB_OFFLINE"]="1"
D=os.path.dirname(os.path.abspath(__file__)); TEN="openai/whisper-large-v3-turbo"; dev="mps"
CAU="""Sáng nay trời mưa to nên tôi đi làm muộn nửa tiếng.
Bà ngoại gửi lên cho hai cân cam và một chai mật ong rừng.
Quán phở đầu ngõ đóng cửa từ tuần trước vì chủ quán về quê.
Con mèo nhà hàng xóm hay trèo sang ban công phơi nắng.
Chuyến tàu đêm từ Hà Nội vào Vinh chạy mất gần sáu tiếng.
Em nhớ tắt bếp trước khi ra khỏi nhà nhé.
Cuốn tiểu thuyết này kể về một gia đình buôn vải ở Hội An.
Lớp học buổi tối có mười hai người, phần lớn đã đi làm.
Anh thợ điện bảo đường dây trong nhà đã cũ, nên thay sớm.
Mùa nước nổi, người dân miền Tây đi hái bông điên điển.
Hợp đồng ghi rõ bên thuê phải báo trước ba mươi ngày.
Cô giáo dặn cả lớp mang theo thước kẻ và bút chì.
Giá cà phê ở Đắk Lắk tăng mạnh trong tháng vừa rồi.
Đội bóng của trường thua trận chung kết trên chấm phạt đền.
Ông cụ ngồi vá lưới trước hiên, thỉnh thoảng nhìn ra biển.
Máy giặt kêu to quá, chắc phải gọi người tới sửa.
Từ sân bay về trung tâm thành phố mất khoảng bốn mươi phút.
Bác sĩ khuyên tôi uống thuốc sau bữa ăn và ngủ sớm.
Hội đồng khoa học sẽ công bố kết quả vào cuối quý này.
Chiếc áo dài may ở phố Hàng Gai được bà giữ hơn ba chục năm.
Nhiệt độ ngoài trời xuống thấp, vùng núi có thể có sương muối.
Muốn nấu canh chua ngon thì phải có me và rau ngổ.
Cầu Trường Tiền bắc qua sông Hương, có sáu vài mười hai nhịp.
Chị kế toán đang đối chiếu hoá đơn với bảng lương.
Đường lên đèo quanh co, tài xế phải đi rất chậm.
Thư viện mở cửa tới chín giờ tối, trừ chủ nhật.
Nhóm kỹ sư thử lại bản vẽ trước khi giao cho xưởng.
Trẻ con trong xóm rủ nhau thả diều trên bờ đê.
Bản tin tối qua nói bão sẽ đổi hướng về phía bắc.
Tôi để quên chìa khoá trong ngăn kéo bàn làm việc.""".split("\n")
def tieng():
    o=[]
    with tempfile.TemporaryDirectory() as t:
        for i,c in enumerate(CAU):
            f=f"{t}/{i}.wav"; subprocess.run(["say","-v","Linh","--data-format=LEI16@16000","-o",f,c],check=True)
            w=wave.open(f); o.append(np.frombuffer(w.readframes(w.getnframes()),"<i2").astype(np.float32)/32768)
    return o
gon=lambda s:re.sub(r"[^\w]+"," ",unicodedata.normalize("NFC",s).lower()).split()
def sai(a,b):
    d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        p,d[0]=d[0],i
        for j,y in enumerate(b,1): p,d[j]=d[j],min(d[j]+1,d[j-1]+1,p+(x!=y))
    return d[-1]
def nen(W,b,g):
    x=W.float(); s=x.shape; x=x.reshape(-1,s[-1]) if g else x.reshape(1,-1)
    if g: assert s[-1]%g==0; x=x.reshape(-1,g)
    M=2**(b-1)-1; h=x.abs().amax(1,keepdim=True)/M; h[h==0]=1
    return (torch.clamp(torch.round(x/h),-M,M)*h).reshape(s).to(W.dtype)
P=WhisperProcessor.from_pretrained(TEN,local_files_only=True); P.tokenizer.set_prefix_tokens(language="vi",task="transcribe",predict_timestamps=False)
m=WhisperForConditionalGeneration.from_pretrained(TEN,local_files_only=True,dtype=torch.float16).to(dev).eval()
A=tieng(); X=P(A,sampling_rate=16000,return_tensors="pt").input_features.to(dev,torch.float16)
lin=[(n,q) for n,q in m.named_modules() if isinstance(q,torch.nn.Linear) and n!="proj_out"]; goc={n:q.weight.detach().to("cpu",copy=True) for n,q in lin}
tong=sum(p.numel() for p in m.parameters()); nl=sum(w.numel() for w in goc.values()); Y=[P.tokenizer(c).input_ids for c in CAU]
@torch.no_grad()
def do():
    import time as _t; t0=_t.time()
    K=[];LP=[];T=[]
    for i in range(0,30,10):
        enc=m.model.encoder(X[i:i+10])
        for k in range(10):
            y=torch.tensor([Y[i+k]],device=dev); e=(enc.last_hidden_state[k:k+1],)
            l=torch.log_softmax(m(encoder_outputs=e,decoder_input_ids=y[:,:-1]).logits[0].float().cpu(),-1)[3:]  # bỏ các token mở đầu
            LP.append(l); T.append(y[0,4:].cpu())
        K+=P.batch_decode(m.generate(X[i:i+10],language="vi",task="transcribe",max_new_tokens=80,num_beams=1,do_sample=False,temperature=0.0),skip_special_tokens=True)
    print('  giây',round(_t.time()-t0),flush=True); return K,LP,T
k0,L0,T0=do(); out={"model":TEN,"so_cau":30,"giong":"say -v Linh (macOS)","so_tham_so":tong,"tham_so_bi_nen":nl,"kq":[]}
def ghi(ten,b,g,k,L):
    e=[sai(gon(c),gon(x)) for c,x in zip(CAU,k)]; n=sum(len(gon(c)) for c in CAU)
    ce=torch.cat([-l.gather(1,t[:,None])[:,0] for l,t in zip(L,T0)]); kl=torch.cat([(a.exp()*(a-c)).sum(1) for a,c in zip(L0,L)])
    doi=torch.cat([a.argmax(1)!=c.argmax(1) for a,c in zip(L0,L)])
    r={"ten":ten,"bit":b,"nhom":g,"wer":round(100*sum(e)/n,1),"cau_co_loi":sum(x>0 for x in e),"ppl":round(float(ce.mean().exp()),3),"kl":round(float(kl.mean()),4),"doi_token_dau_bang_pt":round(100*float(doi.float().mean()),1),"n_token":len(ce),"n_chu":n,"chep":k}
    out["kq"].append(r); print({a:c for a,c in r.items() if a!="chep"},"|",k[2],"|",k[14],flush=True)
ghi("Bản gốc 16 bit",16,None,k0,L0)
for b,g in [(8,32),(4,32),(3,32),(2,32),(4,0),(8,0),(6,32),(5,32)]:
    for n,q in lin: q.weight.data=nen(goc[n].to(dev),b,g)
    k,L,_=do(); ghi(f"{b} bit, "+("nhóm 32" if g else "một thước cho cả ma trận"),b,g or None,k,L)
    json.dump(out,open(f"{D}/luong-tu-hoa-chat-luong.json","w"),ensure_ascii=False,indent=1)
