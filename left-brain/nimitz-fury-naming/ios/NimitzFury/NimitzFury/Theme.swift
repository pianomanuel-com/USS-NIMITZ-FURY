import SwiftUI

// USS-NIMITZ-FURY — minimal black-and-gold design language.
// © 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.
extension Color {
    /// The void outside the viewport.
    static let voidBlack = Color.black
    /// Ship gold — #E8C566.
    static let shipGold = Color(red: 0xE8 / 255.0, green: 0xC5 / 255.0, blue: 0x66 / 255.0)
    /// Dim gold for secondary text and hairlines.
    static let dimGold = Color(red: 0xE8 / 255.0, green: 0xC5 / 255.0, blue: 0x66 / 255.0, opacity: 0.55)
}

extension Font {
    static let shipTitle = Font.system(size: 34, weight: .bold, design: .serif)
    static let shipHeadline = Font.system(size: 20, weight: .semibold, design: .serif)
}

/// A black-and-gold bordered button — the ship's one control shape.
struct ShipButton: View {
    let title: String
    let action: () -> Void

    var body: some View {
        Button(action: action) {
            Text(title)
                .font(.shipHeadline)
                .foregroundColor(.shipGold)
                .frame(maxWidth: .infinity)
                .padding(.vertical, 16)
                .background(Color.voidBlack)
                .overlay(
                    RoundedRectangle(cornerRadius: 10)
                        .stroke(Color.shipGold, lineWidth: 1.5)
                )
        }
        .padding(.horizontal, 32)
    }
}
