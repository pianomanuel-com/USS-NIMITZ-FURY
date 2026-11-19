import SwiftUI
import LocalAuthentication

// Secure login prompt. Credentials are sent to Robert's auth backend over
// HTTPS; nothing is hardcoded and nothing is persisted on the device.
struct LoginView: View {
    @EnvironmentObject private var auth: AuthState

    @State private var username = ""
    @State private var password = ""
    @State private var isWorking = false
    @State private var errorMessage: String?

    // TODO(Robert): point this at your real auth backend login endpoint.
    // It must accept {username, password} JSON over HTTPS and return a
    // session token on HTTP 200.
    private let authEndpoint = URL(string: "https://example.com/api/login")!

    var body: some View {
        NavigationStack {
            VStack(spacing: 20) {
                Image(systemName: "brain.head.profile")
                    .font(.system(size: 64))
                    .foregroundStyle(.tint)
                    .padding(.top, 40)

                Text("Mental Canvas")
                    .font(.largeTitle.bold())

                TextField("Username", text: $username)
                    .textInputAutocapitalization(.never)
                    .autocorrectionDisabled()
                    .textFieldStyle(.roundedBorder)

                SecureField("Password", text: $password)
                    .textFieldStyle(.roundedBorder)

                if let errorMessage {
                    Text(errorMessage)
                        .foregroundStyle(.red)
                        .font(.footnote)
                        .multilineTextAlignment(.center)
                }

                Button {
                    Task { await signIn() }
                } label: {
                    if isWorking {
                        ProgressView()
                            .frame(maxWidth: .infinity)
                    } else {
                        Text("Sign In")
                            .frame(maxWidth: .infinity)
                    }
                }
                .buttonStyle(.borderedProminent)
                .disabled(username.isEmpty || password.isEmpty || isWorking)

                // Biometric re-entry: offered only when the device supports it.
                // First sign-in must always use username + password; biometrics
                // may only unlock a session the server has already issued.
                if biometricsAvailable {
                    Button {
                        authenticateWithBiometrics()
                    } label: {
                        Label("Sign in with Face ID", systemImage: "faceid")
                    }
                }

                Spacer()
            }
            .padding()
            .navigationTitle("Sign In")
        }
    }

    private var biometricsAvailable: Bool {
        let context = LAContext()
        var error: NSError?
        return context.canEvaluatePolicy(.deviceOwnerAuthenticationWithBiometrics, error: &error)
    }

    // Posts credentials to the auth backend. Replace the response handling
    // with Robert's real token exchange; validate the token server-side.
    private func signIn() async {
        isWorking = true
        defer { isWorking = false }
        errorMessage = nil

        var request = URLRequest(url: authEndpoint)
        request.httpMethod = "POST"
        request.setValue("application/json", forHTTPHeaderField: "Content-Type")
        request.httpBody = try? JSONEncoder().encode(
            ["username": username, "password": password]
        )

        do {
            let (data, response) = try await URLSession.shared.data(for: request)
            guard let http = response as? HTTPURLResponse, http.statusCode == 200 else {
                errorMessage = "Sign-in failed. Check your credentials and try again."
                return
            }
            // TODO(Robert): decode and validate the session token in `data`
            // before marking the session authenticated.
            _ = data
            await MainActor.run { auth.signIn(username: username) }
        } catch {
            errorMessage = "Could not reach the server. Check your connection."
        }
    }

    // Biometric gate. Must validate a stored server-issued session token
    // with the backend before signing in — never skip server validation.
    private func authenticateWithBiometrics() {
        let context = LAContext()
        context.evaluatePolicy(
            .deviceOwnerAuthenticationWithBiometrics,
            localizedReason: "Sign in to Mental Canvas"
        ) { success, _ in
            guard success else { return }
            // TODO(Robert): validate the stored session token against your
            // backend here, then call auth.signIn on the main thread.
        }
    }
}
