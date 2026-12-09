// swift-tools-version: 5.9
import PackageDescription

let package = Package(
    name: "NimitzFury",
    platforms: [
        .iOS(.v17),
        .macOS(.v14)
    ],
    products: [
        .library(name: "NimitzFury", targets: ["NimitzFury"]),
    ],
    targets: [
        .target(
            name: "NimitzFury",
            path: "Sources/NimitzFury"
        ),
    ]
)
