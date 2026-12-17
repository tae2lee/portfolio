// WebView 는 테스트 환경에서 그려지지 않으므로, 여기서는 웹 파일이 앱에 들어 있는지만 확인한다.
// 실행: flutter test

import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:yakbongtu_app/main.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  test('웹 시뮬레이터 파일이 assets 에 들어 있다', () async {
    final html = await rootBundle.loadString(kWebEntry);
    expect(html, contains('<html lang="ko" class="app">'));
    expect(html, contains('window.appBack'));
  });

  test('앱 이름', () {
    expect(kAppTitle, '약봉투 안전확인');
  });
}
