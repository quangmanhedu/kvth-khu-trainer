import XCTest
final class Cham: XCTestCase {
  let s = XCUIApplication(bundleIdentifier: "com.apple.mobilesafari"), dt = XCUIApplication(bundleIdentifier: "thu.dingtalk")
  func ghi(_ t: String) { print("KQ| " + t) }
  func chup(_ n: String) { let a = XCTAttachment(screenshot: XCUIScreen.main.screenshot()); a.name = n; a.lifetime = .keepAlways; add(a) }
  func co(_ c: String) -> XCUIElement { s.webViews.descendants(matching: .any).matching(NSPredicate(format: "label CONTAINS %@", c)).firstMatch }
  func mo(_ u: String, _ cho: String) { XCUIDevice.shared.system.open(URL(string: u)!); ghi("mo trang, thay '\(cho)': \(co(cho).waitForExistence(timeout: 90))") }
  // cham that bang bo cham cua Apple, thu toi da 4 lan
  @discardableResult func bam(_ nut: String, _ xong: () -> Bool) -> Bool {
    for i in 1...4 { let e = co(nut); guard e.waitForExistence(timeout: 20) else { ghi("bam '\(nut)': khong thay nut"); return false }
      e.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.5)).tap()
      for _ in 0..<8 { if xong() { ghi("bam '\(nut)': DUOC o lan \(i)"); return true }; sleep(1) } }
    ghi("bam '\(nut)': KHONG DUOC"); chup("hong_" + nut); return false }
  override func setUp() { continueAfterFailure = true }
  func test1_app() { s.launch(); sleep(5)
    mo("http://127.0.0.1:8123/pg.html", "HỆ TRAINER"); sleep(4); chup("1_pg")
    if bam("Video hướng dẫn", { self.co("Hướng dẫn quay tháng 1").exists }) {
      sleep(6); chup("2_video_a"); sleep(5); chup("3_video_b")
      bam("Đóng", { !self.co("Hướng dẫn quay tháng 1").exists }) }
    dingtalk("HỆ TRAINER", "4_trang_that") }
  let sb = XCUIApplication(bundleIdentifier: "com.apple.springboard")
  // bam nut, dong y hop hoi, xem app DingTalk gia co nhan dung dia chi khong
  func dingtalk(_ nut: String, _ anh: String) {
    s.activate(); let e = co(nut); guard e.waitForExistence(timeout: 20) else { ghi("\(nut): khong thay nut"); return }
    for lan in 1...3 { e.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.5)).tap()
      for _ in 0..<12 { sleep(1)
        for a in [s, sb] { for t in ["Open", "Mở"] { let b = a.buttons[t].firstMatch; if b.exists { chup(anh + "_hoi"); b.tap(); sleep(2) } } }
        if dt.state == .runningForeground { let l = dt.staticTexts.matching(NSPredicate(format: "label CONTAINS 'DA NHAN'")).firstMatch; _ = l.waitForExistence(timeout: 8); sleep(1); ghi("\(nut): DINGTALK MO, lan \(lan), \(l.exists ? l.label : "khong nhan dia chi")"); chup(anh + "_ok"); return }
        for a in [s, sb] { let k = a.alerts.firstMatch; if k.exists { ghi("\(nut): bao loi '\(k.label)'"); chup(anh + "_loi"); k.buttons.firstMatch.tap(); return } } } }
    ghi("\(nut): khong co gi xay ra"); chup(anh + "_khong") }
  func test0_doi_chung() { dt.launch(); sleep(2); ghi("app DingTalk gia da cai: \(dt.state == .runningForeground)"); s.launch(); sleep(5)
    for n in ["LOAI MOT", "LOAI HAI", "LOAI BA", "LOAI BON"] { mo("http://127.0.0.1:8123/lk.html?x=\(n.suffix(2))", "LOAI MOT"); sleep(2); dingtalk(n, "0_" + n) } }
  func test2_kho() { s.launch(); sleep(3)
    mo("https://quangmanhedu.github.io/kho-y-tuong-pg/?t=2#tim-anh", "Chép cả lời thoại")
    bam("Chép cả lời thoại", { self.co("Đã chép").exists }); 
    bam("Bắt đầu quay", { self.co("Cảnh 1 trên 4").exists }); chup("k1_quay")
    bam("cảnh tiếp", { self.co("Cảnh 2 trên 4").exists }); bam("Đóng", { !self.co("Cảnh 2 trên 4").exists })
    bam("Tất cả ý", { self.co("Hôm nay quay gì").exists }); chup("k2_dau") }
}
