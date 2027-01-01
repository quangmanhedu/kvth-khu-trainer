import json,subprocess,sys,time
from selenium import webdriver
from selenium.webdriver.safari.options import Options
from selenium.webdriver.common.by import By
may,udid=sys.argv[1],sys.argv[2]; KQ={'may':may}
def chup(n): subprocess.run(['xcrun','simctl','io',udid,'screenshot',f'kq/{n}.png'],timeout=30)
o=Options()
for k,v in {'platformName':'iOS','safari:useSimulator':True,'safari:deviceUDID':udid}.items(): o.set_capability(k,v)
d=webdriver.Safari(options=o); d.set_page_load_timeout(40)
try:
    KQ['trinh_duyet']=d.execute_script('return navigator.userAgent')
    for t in('sale','pg'):
        d.switch_to.default_content(); d.get(f'http://localhost:8123/{t}.html'); time.sleep(6); chup('1_'+t)
        san=d.execute_script('return SAN'); d.switch_to.frame(0)
        KQ[t]=d.execute_script('''var W=innerWidth,h=document.querySelector('.hoi');return {rong:W,tran:document.documentElement.scrollWidth-W,lo:[].filter.call(document.querySelectorAll('body *'),function(e){var r=e.getBoundingClientRect();return r.width&&r.right>W+1&&!e.closest('#tabs')}).slice(0,5).map(function(e){return e.tagName+'.'+e.className}),hoi:h&&h.href,nut:[].map.call(document.querySelectorAll('button'),function(e){return e.textContent.trim().slice(0,24)}).slice(0,14)}''')
        KQ[t]['san']=san
    d.find_element(By.ID,'hdMo').click(); time.sleep(3)
    V='var v=document.querySelector(".hdx video");return v&&{rs:v.readyState,dai:v.duration,t:v.currentTime,dung:v.paused,loi:v.error&&v.error.code}'
    KQ['video_sau_khi_mo']=d.execute_script(V); chup('2_video_mo')
    if (KQ['video_sau_khi_mo'] or {}).get('dung'):
        d.find_element(By.CSS_SELECTOR,'.hdx video').click(); time.sleep(1)
        if d.execute_script(V)['dung']: d.execute_script('document.querySelector(".hdx video").play()')
    time.sleep(8); KQ['video_dang_phat']=d.execute_script(V); chup('3_video_phat')
    d.find_element(By.CSS_SELECTOR,'.hdx .tr button').click(); time.sleep(1); KQ['video_dong']=not d.find_elements(By.CSS_SELECTOR,'.hdx')
    a=d.find_element(By.CSS_SELECTOR,'.hoi'); d.execute_script('arguments[0].scrollIntoView({block:"center"})',a); time.sleep(1); chup('4_truoc_dingtalk')
    try: a.click()
    except Exception as e: KQ['bam_dingtalk']=str(e)[:200]
    time.sleep(5); chup('5_sau_dingtalk')
except Exception as e: KQ['LOI']=repr(e)[:600]; chup('loi')
open('kq/kq.json','w').write(json.dumps(KQ,ensure_ascii=False,indent=1)); print(json.dumps(KQ,ensure_ascii=False,indent=1))
try: d.quit()
except Exception: pass
