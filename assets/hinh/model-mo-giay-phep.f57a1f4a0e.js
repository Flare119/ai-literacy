(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="model-mo-giay-phep"]').forEach(f => {

const B = {
  q3: { ten: 'Qwen Research License', thu: ['Được', 'Giấy phép cho dùng vào nghiên cứu, đánh giá.'], shop: ['Không, trừ khi xin phép', 'Chỉ cho mục đích phi thương mại. Dùng để kinh doanh thì phải xin Alibaba Cloud cấp phép riêng.'], sua: ['Được, phi thương mại', 'Kèm bản giấy phép, ghi rõ file nào đã sửa, giữ dòng ghi công.'], thue: ['Không, trừ khi xin phép', 'Cho thuê là kinh doanh.'] },
  q30: { ten: 'Apache 2.0', thu: ['Được', 'Không phải xin ai.'], shop: ['Được', 'Cho dùng thương mại, không thu tiền.'], sua: ['Được', 'Kèm bản giấy phép, ghi rõ file nào đã sửa, giữ dòng ghi công.'], thue: ['Được', 'Giấy phép không cấm. Không được mượn tên và nhãn hiệu của hãng.'] },
  l4: { ten: 'Llama 4 Community License', thu: ['Được', 'Phải theo bản quy định về các mục đích bị cấm. Riêng model nhận ảnh của họ này thì không cấp quyền cho cá nhân, công ty ở Liên minh châu Âu.'], shop: ['Được, có điều kiện', 'Công ty có trên 700 triệu người dùng mỗi tháng vào lúc bản này ra mắt thì phải xin Meta.'], sua: ['Được, có điều kiện', 'Ghi “Built with Llama” ở chỗ dễ thấy. Model mới phải có chữ “Llama” ở đầu tên.'], thue: ['Được, có điều kiện', 'Kèm bản giấy phép, ghi “Built with Llama”, và vẫn tính ngưỡng 700 triệu người dùng.'] },
  k3: { ten: 'Kimi K3 License', thu: ['Được', 'Phần mở đầu gần như chép giấy phép MIT.'], shop: ['Được', 'Khi sản phẩm vượt 100 triệu người dùng mỗi tháng, hoặc doanh thu tháng vượt 20 triệu đô la, thì phải hiện chữ “Kimi K3” trên giao diện.'], sua: ['Được', 'Giữ dòng bản quyền và bản giấy phép.'], thue: ['Tuỳ doanh thu', 'Nhóm công ty thu trên 20 triệu đô la trong 12 tháng thì phải ký thoả thuận riêng với Moonshot AI trước.'] },
};
const v = n => $('input[name="mm-' + n + '"]:checked', f).value;
const ve = () => { const m = B[v('m')], k = m[v('v')]; $('.so', f).innerHTML = '<b>' + k[0] + '.</b> ' + k[1] + ' <span style="color:var(--chuphu)">(' + m.ten + ')</span>'; };
f.addEventListener('change', ve); ve();
}); })();
