#!/usr/bin/env python3
"""Generate NimitzFury.xcodeproj/project.pbxproj with consistent UUIDs."""
import os, uuid

HERE = os.path.dirname(os.path.abspath(__file__))
PROJDIR = os.path.join(HERE, "NimitzFury", "NimitzFury.xcodeproj")
os.makedirs(PROJDIR, exist_ok=True)

def uid():
    return uuid.uuid4().hex[:24].upper()

swift_files = ["NimitzFuryApp.swift", "ContentView.swift", "Theme.swift",
               "SplashView.swift", "LoginView.swift", "BridgeView.swift",
               "CrewView.swift"]

# IDs
pid_project = uid(); pid_main_group = uid(); pid_app_group = uid()
pid_products_group = uid(); pid_target = uid()
pid_sources = uid(); pid_frameworks = uid(); pid_resources = uid()
pid_app_ref = uid()
pid_proj_cfglist = uid(); pid_tgt_cfglist = uid()
pid_proj_dbg = uid(); pid_proj_rel = uid(); pid_tgt_dbg = uid(); pid_tgt_rel = uid()

file_refs, build_files = {}, {}
for f in swift_files:
    file_refs[f] = uid(); build_files[f] = uid()
file_refs["Assets.xcassets"] = uid(); build_files["Assets.xcassets"] = uid()

L = []
A = L.append
A("// !$*UTF8*$!")
A("{")
A("\tarchiveVersion = 1;")
A("\tclasses = {")
A("\t};")
A("\tobjectVersion = 56;")
A("\tobjects = {")

A("/* Begin PBXBuildFile section */")
for f in swift_files:
    A(f"\t\t{build_files[f]} /* {f} in Sources */ = {{isa = PBXBuildFile; fileRef = {file_refs[f]} /* {f} */; }};")
A(f"\t\t{build_files['Assets.xcassets']} /* Assets.xcassets in Resources */ = {{isa = PBXBuildFile; fileRef = {file_refs['Assets.xcassets']} /* Assets.xcassets */; }};")
A("/* End PBXBuildFile section */")

A("/* Begin PBXFileReference section */")
A(f"\t\t{pid_app_ref} /* NimitzFury.app */ = {{isa = PBXFileReference; explicitFileType = wrapper.application; includeInIndex = 0; path = NimitzFury.app; sourceTree = BUILT_PRODUCTS_DIR; }};")
for f in swift_files:
    A(f"\t\t{file_refs[f]} /* {f} */ = {{isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = {f}; sourceTree = \"<group>\"; }};")
A(f"\t\t{file_refs['Assets.xcassets']} /* Assets.xcassets */ = {{isa = PBXFileReference; lastKnownFileType = folder.assetcatalog; path = Assets.xcassets; sourceTree = \"<group>\"; }};")
A("/* End PBXFileReference section */")

A("/* Begin PBXFrameworksBuildPhase section */")
A(f"\t\t{pid_frameworks} /* Frameworks */ = {{")
A("\t\t\tisa = PBXFrameworksBuildPhase;")
A("\t\t\tbuildActionMask = 2147483647;")
A("\t\t\tfiles = (")
A("\t\t\t);")
A("\t\t\trunOnlyForDeploymentPostprocessing = 0;")
A("\t\t};")
A("/* End PBXFrameworksBuildPhase section */")

A("/* Begin PBXGroup section */")
A(f"\t\t{pid_main_group} = {{")
A("\t\t\tisa = PBXGroup;")
A("\t\t\tchildren = (")
A(f"\t\t\t\t{pid_app_group} /* NimitzFury */,")
A(f"\t\t\t\t{pid_products_group} /* Products */,")
A("\t\t\t);")
A("\t\t\tsourceTree = \"<group>\";")
A("\t\t};")
A(f"\t\t{pid_app_group} /* NimitzFury */ = {{")
A("\t\t\tisa = PBXGroup;")
A("\t\t\tchildren = (")
for f in swift_files + ["Assets.xcassets"]:
    A(f"\t\t\t\t{file_refs[f]} /* {f} */,")
A("\t\t\t);")
A("\t\t\tpath = NimitzFury;")
A("\t\t\tsourceTree = \"<group>\";")
A("\t\t};")
A(f"\t\t{pid_products_group} /* Products */ = {{")
A("\t\t\tisa = PBXGroup;")
A("\t\t\tchildren = (")
A(f"\t\t\t\t{pid_app_ref} /* NimitzFury.app */,")
A("\t\t\t);")
A("\t\t\tname = Products;")
A("\t\t\tsourceTree = \"<group>\";")
A("\t\t};")
A("/* End PBXGroup section */")

A("/* Begin PBXNativeTarget section */")
A(f"\t\t{pid_target} /* NimitzFury */ = {{")
A("\t\t\tisa = PBXNativeTarget;")
A("\t\t\tbuildConfigurationList = " + pid_tgt_cfglist + " /* Build configuration list for PBXNativeTarget \"NimitzFury\" */;")
A("\t\t\tbuildPhases = (")
A(f"\t\t\t\t{pid_sources} /* Sources */,")
A(f"\t\t\t\t{pid_frameworks} /* Frameworks */,")
A(f"\t\t\t\t{pid_resources} /* Resources */,")
A("\t\t\t);")
A("\t\t\tbuildRules = (")
A("\t\t\t);")
A("\t\t\tdependencies = (")
A("\t\t\t);")
A("\t\t\tname = NimitzFury;")
A(f"\t\t\tproductName = NimitzFury;")
A(f"\t\t\tproductReference = {pid_app_ref} /* NimitzFury.app */;")
A("\t\t\tproductType = \"com.apple.product-type.application\";")
A("\t\t};")
A("/* End PBXNativeTarget section */")

A("/* Begin PBXProject section */")
A(f"\t\t{pid_project} /* Project object */ = {{")
A("\t\t\tisa = PBXProject;")
A("\t\t\tattributes = {")
A("\t\t\t\tBuildIndependentTargetsInParallel = 1;")
A("\t\t\t\tLastSwiftUpdateCheck = 1600;")
A("\t\t\t\tLastUpgradeCheck = 1600;")
A("\t\t\t\tTargetAttributes = {")
A(f"\t\t\t\t\t{pid_target} = {{")
A("\t\t\t\t\t\tCreatedOnToolsVersion = 16.0;")
A("\t\t\t\t\t};")
A("\t\t\t\t};")
A("\t\t\t};")
A("\t\t\tbuildConfigurationList = " + pid_proj_cfglist + " /* Build configuration list for PBXProject \"NimitzFury\" */;")
A("\t\t\tcompatibilityVersion = \"Xcode 14.0\";")
A("\t\t\tdevelopmentRegion = en;")
A("\t\t\thasScannedForEncodings = 0;")
A("\t\t\tknownRegions = (")
A("\t\t\t\ten,")
A("\t\t\t\tBase,")
A("\t\t\t);")
A(f"\t\t\tmainGroup = {pid_main_group};")
A(f"\t\t\tproductRefGroup = {pid_products_group} /* Products */;")
A("\t\t\tprojectDirPath = \"\";")
A("\t\t\tprojectRoot = \"\";")
A("\t\t\ttargets = (")
A(f"\t\t\t\t{pid_target} /* NimitzFury */,")
A("\t\t\t);")
A("\t\t};")
A("/* End PBXProject section */")

A("/* Begin PBXResourcesBuildPhase section */")
A(f"\t\t{pid_resources} /* Resources */ = {{")
A("\t\t\tisa = PBXResourcesBuildPhase;")
A("\t\t\tbuildActionMask = 2147483647;")
A("\t\t\tfiles = (")
A(f"\t\t\t\t{build_files['Assets.xcassets']} /* Assets.xcassets in Resources */,")
A("\t\t\t);")
A("\t\t\trunOnlyForDeploymentPostprocessing = 0;")
A("\t\t};")
A("/* End PBXResourcesBuildPhase section */")

A("/* Begin PBXSourcesBuildPhase section */")
A(f"\t\t{pid_sources} /* Sources */ = {{")
A("\t\t\tisa = PBXSourcesBuildPhase;")
A("\t\t\tbuildActionMask = 2147483647;")
A("\t\t\tfiles = (")
for f in swift_files:
    A(f"\t\t\t\t{build_files[f]} /* {f} in Sources */,")
A("\t\t\t);")
A("\t\t\trunOnlyForDeploymentPostprocessing = 0;")
A("\t\t};")
A("/* End PBXSourcesBuildPhase section */")

def cfg_block(cid, name, settings):
    A(f"\t\t{cid} /* {name} */ = {{")
    A("\t\t\tisa = XCBuildConfiguration;")
    A("\t\t\tbuildSettings = {")
    for k, v in settings.items():
        A(f"\t\t\t\t{k} = {v};")
    A("\t\t\t};")
    A(f"\t\t\tname = {name};")
    A("\t\t};")

A("/* Begin XCBuildConfiguration section */")
proj_common = {
    "ALWAYS_SEARCH_USER_PATHS": "NO",
    "CLANG_ANALYZER_NONNULL": "YES",
    "CLANG_CXX_LANGUAGE_STANDARD": '"gnu++20"',
    "COPY_PHASE_STRIP": "NO",
    "ENABLE_STRICT_OBJC_MSGSEND": "YES",
    "GCC_C_LANGUAGE_STANDARD": "gnu17",
    "MTL_FAST_MATH": "YES",
    "CURRENT_PROJECT_VERSION": "1",
    "MARKETING_VERSION": "1.0",
}
tgt_common = {
    "ASSETCATALOG_COMPILER_APPICON_NAME": "AppIcon",
    "ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME": "AccentColor",
    "CODE_SIGN_STYLE": "Automatic",
    "DEVELOPMENT_TEAM": '""',
    "GENERATE_INFOPLIST_FILE": "YES",
    "INFOPLIST_KEY_CFBundleDisplayName": '"USS NIMITZ FURY"',
    "INFOPLIST_KEY_UIApplicationSupportsIndirectInputEvents": "YES",
    'INFOPLIST_KEY_UISupportedInterfaceOrientations_iPad': '"UIInterfaceOrientationPortrait UIInterfaceOrientationPortraitUpsideDown UIInterfaceOrientationLandscapeLeft UIInterfaceOrientationLandscapeRight"',
    'INFOPLIST_KEY_UISupportedInterfaceOrientations_iPhone': '"UIInterfaceOrientationPortrait UIInterfaceOrientationLandscapeLeft UIInterfaceOrientationLandscapeRight"',
    "IPHONEOS_DEPLOYMENT_TARGET": "17.0",
    "LD_RUNPATH_SEARCH_PATHS": '"@executable_path/Frameworks"',
    "PRODUCT_BUNDLE_IDENTIFIER": "com.pianomanuel.nimitzfury",
    "PRODUCT_NAME": '"$(TARGET_NAME)"',
    "SWIFT_EMIT_LOC_STRINGS": "YES",
    "SWIFT_VERSION": "5.0",
    "TARGETED_DEVICE_FAMILY": '"1,2"',
}
cfg_block(pid_proj_dbg, "Debug", {**proj_common,
    "DEBUG_INFORMATION_FORMAT": "dwarf",
    "MTL_ENABLE_DEBUG_INFO": "INCLUDE_SOURCE",
    "ONLY_ACTIVE_ARCH": "YES"})
cfg_block(pid_proj_rel, "Release", {**proj_common,
    "DEBUG_INFORMATION_FORMAT": '"dwarf-with-dsym"',
    "MTL_ENABLE_DEBUG_INFO": "NO"})
cfg_block(pid_tgt_dbg, "Debug", {**tgt_common,
    "SWIFT_ACTIVE_COMPILATION_CONDITIONS": "DEBUG"})
cfg_block(pid_tgt_rel, "Release", dict(tgt_common))
A("/* End XCBuildConfiguration section */")

A("/* Begin XCConfigurationList section */")
for clid, name, c1, c2 in [(pid_proj_cfglist, 'PBXProject "NimitzFury"', pid_proj_dbg, pid_proj_rel),
                            (pid_tgt_cfglist, 'PBXNativeTarget "NimitzFury"', pid_tgt_dbg, pid_tgt_rel)]:
    A(f"\t\t{clid} /* Build configuration list for {name} */ = {{")
    A("\t\t\tisa = XCConfigurationList;")
    A("\t\t\tbuildConfigurations = (")
    A(f"\t\t\t\t{c1} /* Debug */,")
    A(f"\t\t\t\t{c2} /* Release */,")
    A("\t\t\t);")
    A("\t\t\tdefaultConfigurationIsVisible = 0;")
    A("\t\t\tdefaultConfigurationName = Release;")
    A("\t\t};")
A("/* End XCConfigurationList section */")

A("\t};")
A(f"\trootObject = {pid_project} /* Project object */;")
A("}")

with open(os.path.join(PROJDIR, "project.pbxproj"), "w") as f:
    f.write("\n".join(L) + "\n")
print("wrote", os.path.join(PROJDIR, "project.pbxproj"))
