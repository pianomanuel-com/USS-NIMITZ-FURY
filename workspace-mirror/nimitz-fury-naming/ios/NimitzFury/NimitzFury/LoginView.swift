import SwiftUI
// import LocalAuthentication // ← hook biometric sign-in here (MY.UPMC-grade: Face ID + fallback)

/// The door to the ship. Minimal, calm, one thing per screen.
/// © 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.
struct LoginView: View {
    let onDone: () -> Void
    @State private var name: String = ""

    var body: some View {
        VStack(spacing: 24) {
            Spacer()
            Text("USS NIMITZ FURY")
                .font(.shipTitle)
                .foregroundColor(.shipGold)
            Text("Who takes the chair today?")
                .font(.system(size: 16, design: .serif))
                .foregroundColor(.dimGold)

            TextField("Your name", text: $name)
                .textFieldStyle(.roundedBorder)
                .padding(.horizontal, 48)
                .autocorrectionDisabled()

            ShipButton(title: "Take the chair") {
                // TODO: verify identity (biometric + session, MY.UPMC-grade) before this line.
                onDone()
            }
            Spacer()
            Text("Private. Nothing leaves this device without your tap.")
                .font(.caption)
                .foregroundColor(.dimGold)
                .padding(.bottom, 32)
        }
        .background(Color.voidBlack)
    }
}
