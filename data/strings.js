window.STRINGS = {
 "meta": {
  "note": "原创测试文本。译文由本站执行者撰写（属机器/AI 翻译一类），全部未经母语审核。价格金额为示例值。",
  "langs": [
   "zh-CN",
   "zh-TW",
   "en",
   "th",
   "vi",
   "id",
   "ar",
   "ja",
   "ko",
   "de"
  ],
  "currency": {
   "zh-CN": [
    "CNY",
    1299
   ],
   "zh-TW": [
    "TWD",
    5990
   ],
   "en": [
    "USD",
    179.99
   ],
   "th": [
    "THB",
    6490
   ],
   "vi": [
    "VND",
    4590000
   ],
   "id": [
    "IDR",
    2899000
   ],
   "ar": [
    "SAR",
    679
   ],
   "ja": [
    "JPY",
    26800
   ],
   "ko": [
    "KRW",
    239000
   ],
   "de": [
    "EUR",
    169.99
   ]
  },
  "deadline": "2026-12-31T23:59:00+08:00"
 },
 "scenarios": [
  {
   "id": "btn_short",
   "name": "按钮·短",
   "kind": "button",
   "maxLines": 1,
   "src": "确认",
   "t": {
    "zh-CN": "确认",
    "zh-TW": "確認",
    "en": "Confirm",
    "th": "ยืนยัน",
    "vi": "Xác nhận",
    "id": "Konfirmasi",
    "ar": "تأكيد",
    "ja": "確認",
    "ko": "확인",
    "de": "Bestätigen"
   }
  },
  {
   "id": "btn_mid",
   "name": "按钮·中",
   "kind": "button",
   "maxLines": 1,
   "src": "保存更改",
   "t": {
    "zh-CN": "保存更改",
    "zh-TW": "儲存變更",
    "en": "Save changes",
    "th": "บันทึกการเปลี่ยนแปลง",
    "vi": "Lưu thay đổi",
    "id": "Simpan perubahan",
    "ar": "حفظ التغييرات",
    "ja": "変更を保存",
    "ko": "변경 사항 저장",
    "de": "Änderungen speichern"
   }
  },
  {
   "id": "dlg_title",
   "name": "弹窗标题",
   "kind": "title",
   "maxLines": 2,
   "src": "退出前保存草稿？",
   "t": {
    "zh-CN": "退出前保存草稿？",
    "zh-TW": "離開前要儲存草稿嗎？",
    "en": "Save draft before leaving?",
    "th": "บันทึกฉบับร่างก่อนออกไหม",
    "vi": "Lưu bản nháp trước khi thoát?",
    "id": "Simpan draf sebelum keluar?",
    "ar": "هل تريد حفظ المسودة قبل المغادرة؟",
    "ja": "終了する前に下書きを保存しますか？",
    "ko": "나가기 전에 임시 저장할까요?",
    "de": "Entwurf vor dem Verlassen speichern?"
   }
  },
  {
   "id": "dlg_body",
   "name": "弹窗正文",
   "kind": "body",
   "maxLines": 4,
   "src": "你有 3 处修改尚未保存，现在离开将会丢失。",
   "t": {
    "zh-CN": "你有 3 处修改尚未保存，现在离开将会丢失。",
    "zh-TW": "你有 3 處修改尚未儲存，現在離開將會遺失。",
    "en": "You have 3 unsaved changes. They will be lost if you leave now.",
    "th": "คุณมีการเปลี่ยนแปลง 3 รายการที่ยังไม่ได้บันทึก หากออกตอนนี้การเปลี่ยนแปลงจะหายไป",
    "vi": "Bạn có 3 thay đổi chưa lưu. Nếu thoát bây giờ, các thay đổi này sẽ bị mất.",
    "id": "Ada 3 perubahan yang belum disimpan. Perubahan akan hilang jika Anda keluar sekarang.",
    "ar": "لديك 3 تغييرات غير محفوظة. ستفقدها إذا غادرت الآن.",
    "ja": "保存されていない変更が 3 件あります。今終了すると失われます。",
    "ko": "저장하지 않은 변경 사항이 3개 있습니다. 지금 나가면 사라집니다.",
    "de": "Sie haben 3 ungespeicherte Änderungen. Wenn Sie jetzt gehen, gehen sie verloren."
   }
  },
  {
   "id": "price",
   "name": "价格",
   "kind": "label",
   "maxLines": 1,
   "src": "限时价 {p}",
   "fmt": "price",
   "t": {
    "zh-CN": "限时价 {p}",
    "zh-TW": "限時價 {p}",
    "en": "Limited-time price {p}",
    "th": "ราคาพิเศษช่วงจำกัด {p}",
    "vi": "Giá ưu đãi có hạn {p}",
    "id": "Harga terbatas {p}",
    "ar": "سعر لفترة محدودة {p}",
    "ja": "期間限定価格 {p}",
    "ko": "기간 한정가 {p}",
    "de": "Aktionspreis {p}"
   }
  },
  {
   "id": "time",
   "name": "时间",
   "kind": "label",
   "maxLines": 2,
   "src": "活动截止：{d}",
   "fmt": "date",
   "t": {
    "zh-CN": "活动截止：{d}",
    "zh-TW": "活動截止：{d}",
    "en": "Offer ends {d}",
    "th": "สิ้นสุด {d}",
    "vi": "Kết thúc lúc {d}",
    "id": "Berakhir {d}",
    "ar": "ينتهي العرض في {d}",
    "ja": "終了日時：{d}",
    "ko": "종료: {d}",
    "de": "Endet am {d}"
   }
  },
  {
   "id": "qty",
   "name": "数量（复数）",
   "kind": "label",
   "maxLines": 1,
   "src": "已选 {n} 件商品",
   "fmt": "plural",
   "plural": {
    "zh-CN": {
     "other": "已选 {n} 件商品"
    },
    "zh-TW": {
     "other": "已選 {n} 件商品"
    },
    "en": {
     "one": "{n} item selected",
     "other": "{n} items selected"
    },
    "th": {
     "other": "เลือกแล้ว {n} รายการ"
    },
    "vi": {
     "other": "Đã chọn {n} sản phẩm"
    },
    "id": {
     "other": "{n} item dipilih"
    },
    "ar": {
     "zero": "لم تختر أي عنصر",
     "one": "عنصر واحد محدد",
     "two": "عنصران محددان",
     "few": "{n} عناصر محددة",
     "many": "{n} عنصرًا محددًا",
     "other": "{n} عنصر محدد"
    },
    "ja": {
     "other": "{n} 個の商品を選択中"
    },
    "ko": {
     "other": "{n}개 상품 선택됨"
    },
    "de": {
     "one": "{n} Artikel ausgewählt",
     "other": "{n} Artikel ausgewählt"
    }
   }
  },
  {
   "id": "reward",
   "name": "奖励",
   "kind": "body",
   "maxLines": 2,
   "src": "第 7 天签到：获得 120 金币和稀有头像框",
   "t": {
    "zh-CN": "第 7 天签到：获得 120 金币和稀有头像框",
    "zh-TW": "第 7 天簽到：獲得 120 金幣和稀有頭像框",
    "en": "Day 7 check-in: 120 coins + rare avatar frame",
    "th": "เช็กอินวันที่ 7: รับ 120 เหรียญ และกรอบอวตารหายาก",
    "vi": "Điểm danh ngày 7: nhận 120 xu và khung ảnh đại diện hiếm",
    "id": "Check-in hari ke-7: dapat 120 koin dan bingkai avatar langka",
    "ar": "تسجيل اليوم السابع: 120 عملة وإطار صورة رمزية نادر",
    "ja": "7日目ログインボーナス：コイン120枚とレアアイコンフレーム",
    "ko": "7일차 출석: 코인 120개와 희귀 프로필 테두리",
    "de": "Tag 7: 120 Münzen und ein seltener Avatarrahmen"
   }
  },
  {
   "id": "error",
   "name": "错误提示",
   "kind": "body",
   "maxLines": 3,
   "src": "网络连接超时，请检查网络后重试。（E-1043）",
   "t": {
    "zh-CN": "网络连接超时，请检查网络后重试。（E-1043）",
    "zh-TW": "網路連線逾時，請檢查網路後再試一次。（E-1043）",
    "en": "Connection timed out. Check your network and try again. (E-1043)",
    "th": "การเชื่อมต่อหมดเวลา โปรดตรวจสอบเครือข่ายแล้วลองอีกครั้ง (E-1043)",
    "vi": "Kết nối đã hết thời gian chờ. Hãy kiểm tra mạng và thử lại. (E-1043)",
    "id": "Koneksi habis waktu. Periksa jaringan Anda lalu coba lagi. (E-1043)",
    "ar": "انتهت مهلة الاتصال. تحقق من الشبكة وحاول مرة أخرى. (E-1043)",
    "ja": "接続がタイムアウトしました。ネットワークを確認して、もう一度お試しください。(E-1043)",
    "ko": "연결 시간이 초과되었습니다. 네트워크를 확인한 후 다시 시도하세요. (E-1043)",
    "de": "Zeitüberschreitung der Verbindung. Prüfen Sie Ihr Netzwerk und versuchen Sie es erneut. (E-1043)"
   }
  },
  {
   "id": "hmi_nav",
   "name": "车机导航提示",
   "kind": "title",
   "maxLines": 2,
   "src": "300 米后右转进入辅路",
   "t": {
    "zh-CN": "300 米后右转进入辅路",
    "zh-TW": "300 公尺後右轉進入側車道",
    "en": "In 300 m, turn right onto the service road",
    "th": "อีก 300 ม. เลี้ยวขวาเข้าถนนคู่ขนาน",
    "vi": "Sau 300 m, rẽ phải vào đường gom",
    "id": "Dalam 300 m, belok kanan ke jalan samping",
    "ar": "بعد 300 م، انعطف يمينًا إلى الطريق الجانبي",
    "ja": "300 m 先、右方向の側道です",
    "ko": "300m 앞에서 우측 측도로 진입",
    "de": "In 300 m rechts auf die Parallelstraße abbiegen"
   }
  }
 ]
};
