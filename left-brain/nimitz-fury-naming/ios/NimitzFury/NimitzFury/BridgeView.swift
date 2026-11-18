import SwiftUI

/// The bridge: the ship's control panel.
/// 1. Login state · 2. Bridge (this deck) · 3. AI characters (the crew).
/// Plus the patient companion card — one calm thing per screen.
/// © 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.
struct BridgeView: View {
    @State private var showCrew = false

    var body: some View {
        NavigationStack {
            ZStack {
                Color.voidBlack.ignoresSafeArea()
                ScrollView {
                    VStack(spacing: 28) {
                        // Patient companion card — the heart of the app.
                        VStack(spacing: 12) {
                            Text("Today, one step")
                                .font(.shipHeadline)
                                .foregroundColor(.shipGold)
                            Text("The ship walks with you as a patient. "
                                 + "One screen, one step, one moment at a time.")
                                .font(.system(size: 15, design: .serif))
                                .foregroundColor(.dimGold)
                                .multilineTextAlignment(.center)
                                .padding(.horizontal, 40)
                        }
                        .padding(.vertical, 24)
                        .overlay(
                            RoundedRectangle(cornerRadius: 12)
                                .stroke(Color.dimGold, lineWidth: 1)
                        )
                        .padding(.horizontal, 24)

                        // The control panel.
                        ShipButton(title: "1 · Login") {
                            // TODO: session / sign-out sheet.
                        }
                        ShipButton(title: "2 · Bridge") {
                            // You are here.
                        }
                        ShipButton(title: "3 · AI Characters") {
                            showCrew = true
                        }
                    }
                    .padding(.top, 32)
                }
            }
            .navigationTitle("Bridge")
            .navigationBarTitleDisplayMode(.inline)
            .toolbarColorScheme(.dark, for: .navigationBar)
            .sheet(isPresented: $showCrew) {
                CrewView()
            }
        }
    }
}
