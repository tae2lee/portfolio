// 약봉투 안전확인 · 웹 시뮬레이터(v4.2)를 앱에 그대로 담는 Flutter 껍데기
//
// 화면은 전부 assets/www/index.html 이 그린다. Dart 쪽은 네 가지만 맡는다.
//   1. WebView 를 화면 가득 띄우고, 상태바·내비게이션 바는 SafeArea 로 비켜 준다.
//   2. Android 뒤로 가기 버튼을 웹 화면 안의 '뒤로'와 연결한다.
//   3. 앱 밖 주소로 나가는 이동을 막는다(시연 파일은 인터넷을 쓰지 않는다).
//   4. 한글 입력이 깨지지 않도록 WebView 를 Hybrid Composition 방식으로 그린다.
//
// 필요 환경: Flutter 3.24 이상 (PopScope.onPopInvokedWithResult 사용)

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:webview_flutter/webview_flutter.dart';
import 'package:webview_flutter_android/webview_flutter_android.dart';

const String kAppTitle = '약봉투 안전확인';
const String kWebEntry = 'assets/www/index.html';
const Color kPaper = Color(0xFFF3F4F1); // 웹 화면 배경색과 같게 맞춘다

void main() {
  WidgetsFlutterBinding.ensureInitialized();
  // 시니어용 시연이므로 세로 화면으로 고정한다.
  SystemChrome.setPreferredOrientations(const [DeviceOrientation.portraitUp]);
  runApp(const YakbongtuApp());
}

class YakbongtuApp extends StatelessWidget {
  const YakbongtuApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: kAppTitle,
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: const Color(0xFF0E5450)),
        scaffoldBackgroundColor: kPaper,
      ),
      home: const WebShell(),
    );
  }
}

class WebShell extends StatefulWidget {
  const WebShell({super.key});

  @override
  State<WebShell> createState() => _WebShellState();
}

class _WebShellState extends State<WebShell> {
  late final WebViewController _controller;
  bool _loaded = false;

  @override
  void initState() {
    super.initState();
    _controller = WebViewController()
      ..setJavaScriptMode(JavaScriptMode.unrestricted)
      ..setBackgroundColor(kPaper)
      ..setNavigationDelegate(
        NavigationDelegate(
          onPageFinished: (_) {
            if (mounted) setState(() => _loaded = true);
          },
          // 앱 안 파일만 연다. 외부 주소는 막는다.
          onNavigationRequest: (request) {
            final url = request.url;
            if (url.startsWith('file://') || url.startsWith('about:')) {
              return NavigationDecision.navigate;
            }
            return NavigationDecision.prevent;
          },
        ),
      )
      ..loadFlutterAsset(kWebEntry);
  }

  /// Android 뒤로 가기: 웹 화면의 appBack() 을 먼저 부른다.
  /// true  = 웹 안에서 처리함(확인 창 닫기, 이전 화면, 탭에서 홈으로)
  /// false = 더 돌아갈 곳이 없음 → 앱을 닫는다
  Future<void> _handleBack() async {
    bool handled = false;
    try {
      final result = await _controller.runJavaScriptReturningResult(
        'window.appBack ? window.appBack() : false',
      );
      handled = result == true || result.toString() == 'true';
    } catch (_) {
      handled = false;
    }
    if (!handled) {
      await SystemNavigator.pop();
    }
  }

  @override
  Widget build(BuildContext context) {
    return AnnotatedRegion<SystemUiOverlayStyle>(
      // 밝은 배경 위 상태바 아이콘을 어둡게
      value: const SystemUiOverlayStyle(
        statusBarColor: kPaper,
        statusBarIconBrightness: Brightness.dark,
        systemNavigationBarColor: Colors.white,
        systemNavigationBarIconBrightness: Brightness.dark,
      ),
      child: PopScope(
        canPop: false,
        onPopInvokedWithResult: (didPop, result) {
          if (!didPop) _handleBack();
        },
        child: Scaffold(
          body: SafeArea(
            child: Stack(
              children: [
                // 한글 조합 입력이 깨지지 않도록 Hybrid Composition 으로 그린다.
                WebViewWidget.fromPlatformCreationParams(
                  params: AndroidWebViewWidgetCreationParams(
                    controller: _controller.platform,
                    displayWithHybridComposition: true,
                  ),
                ),
                if (!_loaded)
                  const Center(
                    child: CircularProgressIndicator(color: Color(0xFF0E5450)),
                  ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
