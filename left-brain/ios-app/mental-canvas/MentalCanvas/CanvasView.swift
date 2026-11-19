import SwiftUI
import WebKit

// The 3-D mental canvas start page, rendered in a WKWebView.
// This mirrors the website's opening start page inside the app.
struct CanvasView: View {
    // TODO(Robert): set this to the hosted URL of your 3-D mental canvas
    // start page (e.g. https://pianomanuel.com/canvas).
    private let startPageURL = URL(string: "https://example.com")!

    var body: some View {
        WebPageView(url: startPageURL)
            .navigationTitle("Canvas")
            .navigationBarTitleDisplayMode(.inline)
    }
}

// UIViewRepresentable wrapper around WKWebView.
// JavaScript is enabled by default, which the 3-D canvas requires.
struct WebPageView: UIViewRepresentable {
    let url: URL

    func makeUIView(context: Context) -> WKWebView {
        let webView = WKWebView(frame: .zero, configuration: WKWebViewConfiguration())
        webView.load(URLRequest(url: url))
        return webView
    }

    func updateUIView(_ webView: WKWebView, context: Context) {
        // The page is loaded once; no live updates needed.
    }
}
