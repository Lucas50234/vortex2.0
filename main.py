from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.uix.widget import Widget
from jnius import autoclass
from android import activity as android_activity
from android.runnable import run_on_ui_thread
from android.permissions import request_permissions, Permission
import os

PythonActivity = autoclass("org.kivy.android.PythonActivity")
WebView = autoclass("android.webkit.WebView")
WebViewClient = autoclass("android.webkit.WebViewClient")
LayoutParams = autoclass("android.view.ViewGroup$LayoutParams")
VxChromeClient = autoclass("org.vortex.VxChromeClient")

PAGE = "file://" + os.path.join(os.path.dirname(os.path.abspath(__file__)), "www", "index.html")


class VortexApp(App):
    webview = None

    def build(self):
        android_activity.bind(on_activity_result=self.on_result)
        Window.bind(on_keyboard=self.on_key)
        request_permissions([Permission.CAMERA, Permission.RECORD_AUDIO])
        Clock.schedule_once(lambda dt: self.criar_webview(), 0.3)
        return Widget()

    @run_on_ui_thread
    def criar_webview(self):
        act = PythonActivity.mActivity
        wv = WebView(act)
        s = wv.getSettings()
        s.setJavaScriptEnabled(True)
        s.setDomStorageEnabled(True)
        s.setAllowFileAccess(True)
        s.setMediaPlaybackRequiresUserGesture(False)
        wv.setWebViewClient(WebViewClient())
        wv.setWebChromeClient(VxChromeClient(act))
        act.addContentView(wv, LayoutParams(-1, -1))
        self.webview = wv
        wv.loadUrl(PAGE)

    @run_on_ui_thread
    def voltar(self):
        if self.webview is not None and self.webview.canGoBack():
            self.webview.goBack()
        else:
            PythonActivity.mActivity.moveTaskToBack(True)

    def on_key(self, window, key, *args):
        if key == 27:  # botão voltar do Android
            self.voltar()
            return True
        return False

    def on_result(self, request_code, result_code, intent):
        if request_code == VxChromeClient.REQ:
            VxChromeClient.handleResult(result_code, intent)

    def on_pause(self):
        return True


VortexApp().run()
