import json, re, subprocess, sys

PHIEN_BAN = "2026-07-28"
DON = {"DH-1042": "3 hộp bông lan trứng muối, 249.500 đồng, đang giao, dự kiến tới lúc 16:30"}
CONG_CU = [{"name": "tra_don_hang",
            "description": "Xem trạng thái, món và số tiền của một đơn đã đặt. Chỉ đọc.",
            "inputSchema": {"type": "object", "required": ["ma_don"],
                            "properties": {"ma_don": {"type": "string", "description": "Mã đơn, dạng DH-1234"}}}}]

def xu_ly(goi):
    cach, tham_so = goi["method"], goi.get("params", {})
    if cach == "server/discover":
        return {"resultType": "complete", "supportedVersions": [PHIEN_BAN],
                "capabilities": {"tools": {}}, "ttlMs": 60000, "cacheScope": "public"}
    if cach == "tools/list":
        return {"resultType": "complete", "tools": CONG_CU, "ttlMs": 60000, "cacheScope": "public"}
    if cach == "tools/call" and tham_so["name"] == "tra_don_hang":
        ma = str(tham_so["arguments"].get("ma_don", ""))
        if not re.fullmatch(r"DH-\d{4}", ma):
            loi, chu = True, f"Mã đơn phải có dạng DH-1234, bạn đưa '{ma}'. Hỏi lại khách mã in trên tin xác nhận."
        elif ma not in DON:
            loi, chu = True, f"Không có đơn {ma}. Hỏi khách xem lại mã, đừng đoán mã khác."
        else:
            loi, chu = False, f"{ma}: {DON[ma]}"
        return {"resultType": "complete", "isError": loi, "content": [{"type": "text", "text": chu}]}

def may_chu():
    for dong in sys.stdin:
        goi = json.loads(dong)
        kq = xu_ly(goi)
        tra = {"result": kq} if kq else {"error": {"code": -32601, "message": "Không có lệnh này"}}
        print(json.dumps({"jsonrpc": "2.0", "id": goi["id"], **tra}, ensure_ascii=False), flush=True)

def khach():
    may = subprocess.Popen([sys.executable, __file__, "may-chu"], stdin=subprocess.PIPE,
                           stdout=subprocess.PIPE, text=True, encoding="utf-8")
    def hoi(so, cach, **tham_so):
        tham_so["_meta"] = {"io.modelcontextprotocol/protocolVersion": PHIEN_BAN,
                            "io.modelcontextprotocol/clientInfo": {"name": "bai-hoc", "version": "1"},
                            "io.modelcontextprotocol/clientCapabilities": {}}
        may.stdin.write(json.dumps({"jsonrpc": "2.0", "id": so, "method": cach, "params": tham_so}) + "\n")
        may.stdin.flush()
        return json.loads(may.stdout.readline())["result"]
    print("công cụ:", [c["name"] for c in hoi(1, "tools/list")["tools"]])
    for i, ma in enumerate(["DH-1042", "1042", "DH-9999"], 2):
        kq = hoi(i, "tools/call", name="tra_don_hang", arguments={"ma_don": ma})
        print(ma, "| lỗi:", kq["isError"], "|", kq["content"][0]["text"])
    may.stdin.close()

sys.stdin.reconfigure(encoding="utf-8")
sys.stdout.reconfigure(encoding="utf-8")
may_chu() if "may-chu" in sys.argv else khach()
