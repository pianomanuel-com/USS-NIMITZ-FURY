import SwiftUI
import AuthenticationServices

struct SplashView: View {
    @State private var isAuthenticated = false

    var body: some View {
        if isAuthenticated {
            BridgeView()
        } else {
            VStack(spacing: 32) {
                Spacer()
                Text("USS Nimitz Fury")
                    .font(.system(size: 42, weight: .bold))
                Text("Bridge Access")
                    .font(.title2).foregroundStyle(.secondary)
                Spacer()
                VStack(spacing: 16) {
                    SignInWithAppleButton(.signIn) { _ in } onCompletion: { _ in
                        isAuthenticated = true
                    }
                    .frame(height: 50)
                    .padding(.horizontal, 40)

                    Button("Sign in with Google") {
                        // Google Sign-In via SDK
                    }
                    .frame(maxWidth: .infinity, minHeight: 50)
                    .padding(.horizontal, 40)
                    .buttonStyle(.bordered)

                    Button("Sign in with GitHub") {
                        // GitHub OAuth via ASWebAuthenticationSession
                    }
                    .frame(maxWidth: .infinity, minHeight: 50)
                    .padding(.horizontal, 40)
                    .buttonStyle(.bordered)
                }
                Spacer()
            }
        }
    }
}
