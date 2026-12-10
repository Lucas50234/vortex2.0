package org.vortex;

import android.app.Activity;
import android.content.Intent;
import android.net.Uri;
import android.webkit.PermissionRequest;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebView;

public class VxChromeClient extends WebChromeClient {
    public static ValueCallback<Uri[]> pending;
    public static final int REQ = 7001;
    private final Activity activity;

    public VxChromeClient(Activity a) {
        activity = a;
    }

    @Override
    public boolean onShowFileChooser(WebView w, ValueCallback<Uri[]> cb, FileChooserParams params) {
        if (pending != null) {
            pending.onReceiveValue(null);
        }
        pending = cb;
        try {
            Intent i = params.createIntent();
            activity.startActivityForResult(i, REQ);
        } catch (Exception e) {
            pending = null;
            return false;
        }
        return true;
    }

    @Override
    public void onPermissionRequest(final PermissionRequest request) {
        activity.runOnUiThread(new Runnable() {
            public void run() {
                request.grant(request.getResources());
            }
        });
    }

    public static void handleResult(int code, Intent data) {
        if (pending == null) {
            return;
        }
        pending.onReceiveValue(WebChromeClient.FileChooserParams.parseResult(code, data));
        pending = null;
    }
}
