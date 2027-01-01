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
    let sb = XCUIApplication(bundleIdentifier: "com.apple.springboard")
    let hoi = { () -> XCUIElement? in for a in [self.s, sb] { let b = a.buttons.matching(NSPredicate(format: "label IN %@", ["Open", "Mở"])).firstMatch; if b.exists { return b } }; return nil }
    if bam("HỆ TRAINER", { hoi() != nil || self.dt.state == .runningForeground }) { chup("4_hoi_mo_dingtalk"); hoi()?.tap()
      ghi("DingTalk gia mo len: \(dt.wait(for: .runningForeground, timeout: 20))")
      let l = dt.staticTexts.matching(NSPredicate(format: "label CONTAINS 'DA NHAN'")).firstMatch; ghi("dia chi nhan duoc: \(l.waitForExistence(timeout: 10) ? l.label : "khong co")"); chup("5_dingtalk") } }
  func test2_kho() { s.launch(); sleep(3)
    mo("https://quangmanhedu.github.io/kho-y-tuong-pg/?t=2#tim-anh", "Chép cả lời thoại")
    bam("Chép cả lời thoại", { self.co("Đã chép").exists }); 
    bam("Bắt đầu quay", { self.co("Cảnh 1 trên 4").exists }); chup("k1_quay")
    bam("cảnh tiếp", { self.co("Cảnh 2 trên 4").exists }); bam("Đóng", { !self.co("Cảnh 2 trên 4").exists })
    bam("Tất cả ý", { self.co("Hôm nay quay gì").exists }); chup("k2_dau") }
}
