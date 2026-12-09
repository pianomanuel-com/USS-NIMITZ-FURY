import SwiftUI

// The fly-in splash: a slow zoom toward the ship, then the bridge.
// Demo spec calls for a 30–40 second cinematic; the full motion piece
// (laughing-crew finale) drops in as a video asset — see CrewView.
// Tap anywhere to skip. © 2026 Joseph Robert Manuel, IV. All rights reserved.
struct SplashView: View {
    /// Full cinematic length in seconds (demo spec: 30–40).
    private let cinematicLength: Double = 35
    let onDone: () -> Void

    @State private var zoom: CGFloat = 0.6
    @State private var glow: Double = 0.0
    @State private var elapsed: Double = 0

    var body: some View {
        ZStack {
            Color.voidBlack.ignoresSafeArea()

            VStack(spacing: 18) {
                Spacer()
                // Ship glyph — replaced by the cinematic zoom when the asset lands.
                Image(systemName: "paperplane.fill")
                    .font(.system(size: 90))
                    .foregroundColor(.shipGold)
                    .scaleEffect(zoom)
                    .opacity(0.35 + glow * 0.65)
                    .rotationEffect(.degrees(-45))
                Text("USS NIMITZ FURY")
                    .font(.shipTitle)
                    .foregroundColor(.shipGold)
                    .opacity(glow)
                Text("one step at a time")
                    .font(.system(size: 15, design: .serif))
                    .italic()
                    .foregroundColor(.dimGold)
                    .opacity(glow)
                Spacer()
                // Progress hairline.
                GeometryReader { geo in
                    Rectangle()
                        .fill(Color.shipGold)
                        .frame(width: geo.size.width * CGFloat(min(elapsed / cinematicLength, 1.0)), height: 2)
                }
                .frame(height: 2)
                .padding(.horizontal, 48)
                Text("tap to skip")
                    .font(.caption)
                    .foregroundColor(.dimGold)
                    .padding(.bottom, 40)
            }
        }
        .contentShape(Rectangle())
        .onTapGesture { onDone() }
        .onAppear {
            withAnimation(.easeInOut(duration: cinematicLength)) {
                zoom = 1.6
                glow = 1.0
            }
            // Advance the clock; finish when the cinematic ends.
            Timer.scheduledTimer(withTimeInterval: 0.25, repeats: true) { timer in
                elapsed += 0.25
                if elapsed >= cinematicLength {
                    timer.invalidate()
                    onDone()
                }
            }
        }
    }
}
