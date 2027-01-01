import json,subprocess,sys,time
from selenium import webdriver
from selenium.webdriver.safari.options import Options
from selenium.webdriver.common.by import By
import threading,functools,http.server,socketserver,urllib.request
class MC(http.server.ThreadingHTTPServer):
    def server_bind(self): socketserver.TCPServer.server_bind(self); self.server_name='x'; self.server_port=8123   # bỏ bước tra tên máy, trên Mac bước này treo rất lâu
class TL(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): print('  trang gọi',a[1],flush=True)
threading.Thread(target=MC(('127.0.0.1',8123),functools.partial(TL,directory='trang')).serve_forever,daemon=True).start()
print('máy chủ thử:',urllib.request.urlopen('http://127.0.0.1:8123/pg.html',timeout=10).status,flush=True)
may,udid=sys.argv[1],sys.argv[2]; KQ={'may':may}
def chup(n):
    try: subprocess.run(['xcrun','simctl','io',udid,'screenshot',f'kq/{n}.png'],timeout=75)
    except Exception as e: KQ.setdefault('khong_chup_duoc',[]).append(n)
def bam(ten,css,xong,lan=5):
    """Chạm thật. Máy giả lập chậm có thể biến chạm thành nhấn giữ nên được thử lại; ghi rõ số lần."""
    for i in range(1,lan+1):
        try: d.find_element(By.CSS_SELECTOR,css).click()
        except Exception as e: KQ.setdefault('loi_bam',[]).append(ten+': '+type(e).__name__)
        for _ in range(6):
            time.sleep(.7)
            if d.execute_script('return !!('+xong+')'): KQ.setdefault('bam',{})[ten]=f'được ở lần {i}'; return True
        d.execute_script('getSelection().removeAllRanges()'); time.sleep(3)
    KQ.setdefault('bam',{})[ten]='KHÔNG được sau %d lần'%lan; return False
o=Options()
for k,v in {'platformName':'iOS','safari:useSimulator':True,'safari:deviceUDID':udid}.items(): o.set_capability(k,v)
d=webdriver.Safari(options=o); d.set_page_load_timeout(90); d.set_script_timeout(20)
try:
    KQ['trinh_duyet']=d.execute_script('return navigator.userAgent')
    time.sleep(45)   # chờ máy giả lập mới bật làm xong việc nền
    d.get('https://quangmanhedu.github.io/kho-y-tuong-pg/#tim-anh'); time.sleep(5)
    KQ['kho']=d.execute_script('return {canh:document.querySelectorAll(".canh li").length,tran:document.documentElement.scrollWidth-innerWidth}')
    bam('kho: chép','[data-chep]','document.querySelector(".bao")'); KQ['kho']['chep']=d.execute_script('var b=document.querySelector(".bao");return b&&b.textContent')
    if bam('kho: bắt đầu quay','[data-quay]','document.querySelector(".quay")'):
        chup('k2_quay'); bam('kho: cảnh tiếp','[data-toi]','document.querySelectorAll(".vach .r").length===2'); bam('kho: đóng','.quay [data-thoat]','!document.querySelector(".quay")')
    bam('kho: về danh sách','[data-ve]','document.querySelector(".nay")'); chup('k3_dau')
    for t in('sale','pg'):
        d.switch_to.default_content(); d.get(f'http://127.0.0.1:8123/{t}.html'); time.sleep(6); chup('1_'+t)
        san=d.execute_script('return SAN'); d.switch_to.frame(0)
        KQ[t]=d.execute_script('''var W=innerWidth,h=document.querySelector('.hoi');return {rong:W,tran:document.documentElement.scrollWidth-W,lo:[].filter.call(document.querySelectorAll('body *'),function(e){var r=e.getBoundingClientRect();return r.width&&r.right>W+1&&!e.closest('#tabs')}).slice(0,5).map(function(e){return e.tagName+'.'+e.className}),hoi:h&&h.href,nut:[].map.call(document.querySelectorAll('button'),function(e){return e.textContent.trim().slice(0,24)}).slice(0,14)}''')
        KQ[t]['san']=san
    bam('mở video','#hdMo','document.querySelector(".hdx video")'); time.sleep(4)
    V='var v=document.querySelector(".hdx video");return v&&{rs:v.readyState,dai:v.duration,t:v.currentTime,dung:v.paused,loi:v.error&&v.error.code}'
    KQ['video_sau_khi_mo']=d.execute_script(V); chup('2_video_mo')
    if (KQ['video_sau_khi_mo'] or {}).get('dung'):
        d.find_element(By.CSS_SELECTOR,'.hdx video').click(); time.sleep(1)
        if d.execute_script(V)['dung']: d.execute_script('document.querySelector(".hdx video").play()')
    time.sleep(8); KQ['video_dang_phat']=d.execute_script(V); chup('3_video_phat')
    bam('đóng video','.hdx .tr button','!document.querySelector(".hdx")')
    a=d.find_element(By.CSS_SELECTOR,'.hoi'); d.execute_script('arguments[0].scrollIntoView({block:"center"})',a); time.sleep(1); chup('4_truoc_dingtalk')
    try: a.click()
    except Exception as e: KQ['bam_dingtalk']=str(e)[:200]
    time.sleep(5); chup('5_sau_dingtalk')
except Exception as e: KQ['LOI']=repr(e)[:600]; chup('loi')
open('kq/kq.json','w').write(json.dumps(KQ,ensure_ascii=False,indent=1)); print(json.dumps(KQ,ensure_ascii=False,indent=1))
try: d.quit()
except Exception: pass
