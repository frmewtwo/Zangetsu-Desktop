import 'dart:io';

import 'package:flutter/foundation.dart';

/// Uses the shared desktop views while keeping native services platform-specific.
bool get hasDesktopUi =>
    !kIsWeb &&
    (defaultTargetPlatform == TargetPlatform.windows ||
        defaultTargetPlatform == TargetPlatform.linux);

/// True when the GTK runner owns the current Flutter window.
bool get hasLinuxWindow =>
    Platform.isLinux && defaultTargetPlatform == TargetPlatform.linux;
