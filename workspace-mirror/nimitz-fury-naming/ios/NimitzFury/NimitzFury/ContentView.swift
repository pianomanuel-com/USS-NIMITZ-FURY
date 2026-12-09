import SwiftUI

// Root screen state machine: splash → login → bridge.
// © 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.
enum ShipScreen {
    case splash
    case login
    case bridge
}

struct ContentView: View {
    @State private var screen: ShipScreen = .splash

    var body: some View {
        ZStack {
            Color.voidBlack.ignoresSafeArea()
            switch screen {
            case .splash:
                SplashView(onDone: { screen = .login })
            case .login:
                LoginView(onDone: { screen = .bridge })
            case .bridge:
                BridgeView()
            }
        }
        .preferredColorScheme(.dark)
    }
}

struct ContentView_Previews: PreviewProvider {
    static var previews: some View {
        ContentView()
    }
}
