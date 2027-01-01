import UIKit
@main class A: UIResponder, UIApplicationDelegate { var window: UIWindow?
 let l = UILabel()
 func application(_ a: UIApplication, didFinishLaunchingWithOptions o: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
  window = UIWindow(frame: UIScreen.main.bounds); let v = UIViewController(); v.view.backgroundColor = .white
  l.frame = UIScreen.main.bounds.insetBy(dx: 20, dy: 80); l.numberOfLines = 0; l.text = "App DingTalk gia"; v.view.addSubview(l)
  window!.rootViewController = v; window!.makeKeyAndVisible(); return true }
 func application(_ a: UIApplication, open u: URL, options: [UIApplication.OpenURLOptionsKey: Any] = [:]) -> Bool { l.text = "DA NHAN: " + u.absoluteString; return true } }
