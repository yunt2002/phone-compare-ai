from models import PhoneSpec

PHONES: list[PhoneSpec] = [
  {
    "id": "iphone-17-pro-max",
    "name": "iPhone 17 Pro Max",
    "brand": "Apple",
    "releaseDate": "2025년 9월",
    "price": "205만원~",
    "image": "https://images.unsplash.com/photo-1695048133142-1a20484d2569?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "Apple A19 Pro (2nm TSMC 최초 제조)",
      "display": "6.9인치 Super Retina XDR OLED (120Hz ProMotion)",
      "ramStorage": "12GB RAM (드디어 램 업그레이드) / 256GB - 1TB Storage",
      "battery": "4,910 mAh (최대 30W 충전 지원)",
      "camera": "48MP 메인 + 48MP 초광각 + 48MP 5배 망원 (트리플 고화소 완성)",
      "weight": "221g",
      "thickness": "8.25mm",
      "os": "iOS 19 (출시 초기 OS)"
    },
    "pros": [
      {
        "title": "2nm 공정의 A19 Pro 혁신",
        "desc": "최초의 TSMC 2nm 패키징을 통해 발열을 획기적으로 개선하고 전력 효율성과 온디바이스 AI 연산 속도를 대폭 높였습니다."
      },
      {
        "title": "드디어 가용된 12GB RAM",
        "desc": "기존 8GB의 갑갑함을 해소하고 넉넉한 12GB 탑재로 멀티태스킹과 생성형 AI 성능을 안정적으로 보장합니다."
      }
    ],
    "cons": [
      {
        "title": "압도적으로 살인적인 출시가",
        "desc": "기본 메모서 256GB 시동부터 가볍게 205만 원 선을 터치하는 잔인한 실구매 장벽이 존재합니다."
      }
    ],
    "controversies": [
      {
        "title": "번들 악세서리 축소 유지",
        "desc": "별도의 충전 어댑터 패키지를 환경 보호 핑계 하에 계속 누락하는 아쉬운 탄소 중립 단가 절감이 존재합니다.",
        "severity": "medium"
      }
    ]
  },
  {
    "id": "iphone-17-pro",
    "name": "iPhone 17 Pro",
    "brand": "Apple",
    "releaseDate": "2025년 9월",
    "price": "170만원~",
    "image": "https://images.unsplash.com/photo-1695048133142-1a20484d2569?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "Apple A19 Pro (2nm TSMC 제조)",
      "display": "6.3인치 Super Retina XDR OLED (120Hz ProMotion)",
      "ramStorage": "12GB RAM / 128GB - 1TB Storage",
      "battery": "3,800 mAh",
      "camera": "48MP 메인 + 48MP 초광각 + 48MP 5배 망원",
      "weight": "189g",
      "thickness": "8.25mm",
      "os": "iOS 19 (출시 초기 OS)"
    },
    "pros": [
      {
        "title": "최상의 한 손맛 플래그십",
        "desc": "소형 바디에 드디어 12GB 램과 트리플 고화소 48MP 전방위 렌즈 솔루션을 탑재하여 최고의 응축력을 자랑합니다."
      }
    ],
    "cons": [
      {
        "title": "경쟁사 대비 더딘 충전력 가공",
        "desc": "여전한 유선 최대 27W 규격 제한으로 완전 무선/유선 완충에 다소 시간이 지체됩니다."
      }
    ],
    "controversies": []
  },
  {
    "id": "iphone-17-air",
    "name": "iPhone 17 Air",
    "brand": "Apple",
    "releaseDate": "2025년 9월",
    "price": "180만원~",
    "image": "https://images.unsplash.com/photo-1621570074981-ee6a0145c8b5?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "Apple A19 Bionic (3nm)",
      "display": "6.6인치 OLED (드디어 무려 120Hz ProMotion 탑재!)",
      "ramStorage": "8GB RAM / 128GB - 512GB Storage",
      "battery": "3,150 mAh (초슬림 설계에 따른 물리적 최소화)",
      "camera": "48MP 싱글 메인 카메라 (두께를 위해 과감히 렌즈 단일화)",
      "weight": "165g (매우 경이롭고 가벼움)",
      "thickness": "5.4mm - 6.0mm 내외 (사상 초유의 극강 슬림 디테일)",
      "os": "iOS 19 (출시 초기 OS)"
    },
    "pros": [
      {
        "title": "가공할 초박형 익스트림 슬림 핏",
        "desc": "가장 얇은 휴대폰 지위를 노리는 극약의 두께와 165g의 깃털 같은 무게로 엄청난 그립 혁신을 세웠습니다."
      },
      {
        "title": "일반 에디션에도 ProMotion 120Hz",
        "desc": "기대와 염원 속에 드디어 일반형 포지션에도 120Hz 부드러운 화면 속도가 완전 탑재되었습니다."
      }
    ],
    "cons": [
      {
        "title": "상극의 단일 카메라 레이아웃",
        "desc": "180만 원이 시작되는 초고가 패키지인데도 줌/초광각 렌즈가 전무한 단 1개의 후면 단일(Single) 기본 렌즈만 가집니다."
      },
      {
        "title": "물리 한계에 직면한 배터리 라이프",
        "desc": "5mm대 초경량 두께를 빚느라 넓은 서브 전지가 거세되어 하루 이상 종일 헤비 사용 시 충전 단독 의존이 불가피합니다."
      }
    ],
    "controversies": [
      {
        "title": "프리미엄 두께 거품 가격 논란",
        "desc": "일반 부품 원가 대비 오직 폼팩터 가공 디자인 요소만으로 하이 시동 가치를 매겨 역대급 원가 가성비 지탄을 샀습니다.",
        "severity": "high"
      }
    ]
  },
  {
    "id": "iphone-17",
    "name": "iPhone 17",
    "brand": "Apple",
    "releaseDate": "2025년 9월",
    "price": "135만원~",
    "image": "https://images.unsplash.com/photo-1510557880182-3d4d3cba35a5?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "Apple A19 Bionic (3nm)",
      "display": "6.1인치 OLED (드디어 120Hz ProMotion 완결)",
      "ramStorage": "8GB RAM / 128GB - 512GB Storage",
      "battery": "3,300 mAh",
      "camera": "48MP 메인 + 12MP 초광각",
      "weight": "172g",
      "thickness": "7.80mm",
      "os": "iOS 19 (출시 초기 OS)"
    },
    "pros": [
      {
        "title": "가벼운 무게와 ProMotion 120Hz",
        "desc": "기본 라인에도 드디어 120Hz 주사율 정전 지원이 가능해져 보급 차별을 지웠습니다."
      }
    ],
    "cons": [
      {
        "title": "물리 광학 망원 렌즈 배제 방식",
        "desc": "피사체 접근 촬영 시 여전히 전용 광학 줌이 없으므로 디지털 손실 확대에 기대어야 하는 한계가 존재합니다."
      }
    ],
    "controversies": []
  },
  {
    "id": "iphone-16-pro-max",
    "name": "iPhone 16 Pro Max",
    "brand": "Apple",
    "releaseDate": "2024년 9월",
    "price": "190만원~",
    "image": "https://images.unsplash.com/photo-1695048133142-1a20484d2569?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "Apple A18 Pro (3nm)",
      "display": "6.9인치 Super Retina XDR OLED (120Hz)",
      "ramStorage": "8GB RAM / 256GB - 1TB Storage",
      "battery": "4,685 mAh (최대 25W 무선충전)",
      "camera": "48MP 메인 + 48MP 초광각 + 12MP 5배 망원",
      "weight": "227g",
      "thickness": "8.25mm",
      "os": "iOS 18 (출시 지원)"
    },
    "pros": [
      {
        "title": "최상의 배터리 라이프",
        "desc": "하드웨어 및 칩셋 전력 효율화로 유례없이 긴 실사용 사용량을 보장합니다."
      },
      {
        "title": "카메라 컨트롤 버튼 도입",
        "desc": "우측 측면 햅틱 반응형 물리 슬라이드 버튼으로 렌즈 제어가 수월합니다."
      }
    ],
    "cons": [
      {
        "title": "거대하고 둔중한 포지셔닝",
        "desc": "화면이 6.9인치로 늘어난 만큼 한 손 쥐기 및 주머니 속 수납 편의성이 눈에 띄게 하락했습니다."
      },
      {
        "title": "램 용량 8GB 고집",
        "desc": "초기 AI 모델 배포에는 차질없으나 향후 고사양 로컬 생성 모델 가동 시 병목이 유발됩니다."
      }
    ],
    "controversies": [
      {
        "title": "카메라 컨트롤 오인식 및 터치 튕김",
        "desc": "우측 센스 키 위치가 손가락이 닿기 애매해 촬영 시 폰이 흔들리는 고질적 악영향이 지목됩니다.",
        "severity": "medium"
      }
    ]
  },
  {
    "id": "iphone-16-pro",
    "name": "iPhone 16 Pro",
    "brand": "Apple",
    "releaseDate": "2024년 9월",
    "price": "155만원~",
    "image": "https://images.unsplash.com/photo-1695048133142-1a20484d2569?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "Apple A18 Pro (3nm)",
      "display": "6.3인치 Super Retina XDR OLED (120Hz)",
      "ramStorage": "8GB RAM / 128GB - 1TB Storage",
      "battery": "3,582 mAh",
      "camera": "48MP 메인 + 48MP 초광각 + 12MP 5배 망원 (기존 프로 맥스 줌 탑재)",
      "weight": "199g",
      "thickness": "8.25mm",
      "os": "iOS 18 (출시 지원)"
    },
    "pros": [
      {
        "title": "프로급 5배 망원의 편안한 전개",
        "desc": "더 큰 6.3인치 화면 무게 균형에 걸맞게 드디어 프로에도 테트라프리즘 5배 광학 망원이 채택되었습니다."
      }
    ],
    "cons": [
      {
        "title": "진짜 무거워진 본체(199g)",
        "desc": "190g대를 벗어나 손수건 한 장만큼 무게가 증가하여 가볍게 쓰기는 고생스럽습니다."
      }
    ],
    "controversies": []
  },
  {
    "id": "iphone-16",
    "name": "iPhone 16",
    "brand": "Apple",
    "releaseDate": "2024년 9월",
    "price": "125만원~",
    "image": "https://images.unsplash.com/photo-1510557880182-3d4d3cba35a5?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "Apple A18 (3nm)",
      "display": "6.1인치 OLED 디스플레이 (끝끝내 아쉬운 60Hz)",
      "ramStorage": "8GB RAM (Apple intelligence 지원 필수 탑재)",
      "battery": "3,561 mAh",
      "camera": "48MP 메인 + 12MP 초광각",
      "weight": "170g",
      "thickness": "7.8mm",
      "os": "iOS 18 (출시 지원)"
    },
    "pros": [
      {
        "title": "기본 모델 액션 버튼 탑재",
        "desc": "이전 세대 프로의 전유물이던 동작 제어 버튼이 일원화 설계되었습니다."
      }
    ],
    "cons": [
      {
        "title": "기가 막힌 60Hz 화면 고수",
        "desc": "백만 원이 훌쩍 넘는 스마트폰인데도 부드러움 면에서 60Hz 프레임 속도는 경악을 금치 못한다는 평입니다."
      }
    ],
    "controversies": []
  },
  {
    "id": "iphone-15-pro-max",
    "name": "iPhone 15 Pro Max",
    "brand": "Apple",
    "releaseDate": "2023년 9월",
    "price": "160만원선 (출시가 190만원)",
    "image": "https://images.unsplash.com/photo-1695048133142-1a20484d2569?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "Apple A17 Pro (3nm)",
      "display": "6.7인치 OLED (120Hz ProMotion)",
      "ramStorage": "8GB RAM / 256GB - 1TB Storage",
      "battery": "4,441 mAh (최초 USB-C 3.0 탑재)",
      "camera": "48MP 메인 + 12MP 초광각 + 12MP 5배 망원",
      "weight": "221g (최초 티타늄 외장 적용)",
      "thickness": "8.25mm",
      "os": "iOS 17 (출시 지원)"
    },
    "pros": [
      {
        "title": "티타늄 프레임으로 극장 감량",
        "desc": "기존의 스테인리스 강판 대신 가벼운 티타늄 가공으로 손목의 부담감을 매우 드라마틱하게 줄였습니다."
      },
      {
        "title": "드디어 도입된 USB Type-C 포트",
        "desc": "독자 전용 규격인 라이트닝의 쇠락을 끝내고 타 기종과의 충전 동치 호환성을 완성했습니다."
      }
    ],
    "cons": [
      {
        "title": "기이한 발열 패턴 리스크",
        "desc": "초도 생산품 위주로 3nm 초기 조립 및 단열 처리 설계 상에 결함이 의심되어 고사양 게임 시 48도 이상 치솟아 불을 뿜었습니다."
      }
    ],
    "controversies": [
      {
        "title": "FineWoven 친환경 사기 가죽 고질 논란",
        "desc": "야심 차게 개발한 패브릭 가죽 대체 케이스가 가벼운 문지름에도 쉽게 지워지지 않는 흉터 오염 자국을 남겨 환불 소동을 빚었습니다.",
        "severity": "medium"
      }
    ]
  },
  {
    "id": "iphone-x",
    "name": "iPhone X",
    "brand": "Apple",
    "releaseDate": "2017년 11월",
    "price": "희귀 중고 기종 및 소장용",
    "image": "https://images.unsplash.com/photo-1510557880182-3d4d3cba35a5?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "Apple A11 Bionic (10nm)",
      "display": "5.8인치 OLED (60Hz M자 노치 최초의 형태)",
      "ramStorage": "3GB RAM / 64GB - 256GB Storage",
      "battery": "2,716 mAh",
      "camera": "12MP 듀얼 렌즈 (듀얼 광학식 무빙 OIS)",
      "weight": "174g",
      "thickness": "7.7mm",
      "os": "iOS 16 (역사적인 메이저 완봉)"
    },
    "pros": [
      {
        "title": "전면 홈버튼 전격 폐지 및 Face ID",
        "desc": "기존 터치아이디를 과감히 부수고 3D 안면 정밀 맵 보안 기술을 열어 스마트폰 2세대를 상징하는 개척자가 됐습니다."
      }
    ],
    "cons": [
      {
        "title": "M자형 노치 레이아웃의 충격적 불만",
        "desc": "디스플레이 윗부분을 뭉텅 잘라 놓은 비주얼 탓에 탈모 폰이라 불리는 등 전례 없는 야유를 수렴했습니다."
      }
    ],
    "controversies": [
      {
        "title": "액정 영하 온도 센서 불통 현상",
        "desc": "겨울철 야외 영하 날씨로 나갈 시 화면이 꽝 얼어붙어 터치 반응이 아예 단선 먹통이 되는 버그가 도마 위에 올랐습니다.",
        "severity": "high"
      }
    ]
  },
  {
    "id": "iphone-6s",
    "name": "iPhone 6s",
    "brand": "Apple",
    "releaseDate": "2015년 9월",
    "price": "컬렉터 소장용 단종",
    "image": "https://images.unsplash.com/photo-1510557880182-3d4d3cba35a5?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "Apple A9 (삼성 14nm / TSMC 16nm 제조)",
      "display": "4.7인치 Retina LCD (60Hz 주사율)",
      "ramStorage": "2GB LPDDR4 (명기를 완성시킨 전율의 증설)",
      "battery": "1,715 mAh",
      "camera": "12MP 싱글 메인 후면",
      "weight": "143g",
      "thickness": "7.1mm",
      "os": "iOS 15 (좀비 같은 6년간의 무료 수명 연장)"
    },
    "pros": [
      {
        "title": "6년간 지속된 위대한 보안 지원",
        "desc": "2015년에 태어나 2021년 iOS 15 메이저 지점까지 함께 돌파하며 생체 내구성을 제대로 증명했습니다."
      },
      {
        "title": "강력한 3D Touch 기능 내장",
        "desc": "압력의 미세 강도를 액정이 직접 감지하여 쿡 눌러서 미리 보기하는 뛰어난 햅틱 UX를 수립했습니다."
      }
    ],
    "cons": [
      {
        "title": "외출 2시간이면 사라지는 배터리",
        "desc": "물리 전지 용량이 비정상적으로 소용량이라 카카오톡 대화만 봐도 퍼센티지가 무시무시하게 주저앉았습니다."
      }
    ],
    "controversies": [
      {
        "title": "삼성 vs TSMC 칩셋 제조 국가 성능 파탄",
        "desc": "같은 가격을 냈으나 들어간 위탁 제조 칩셋 제조사에 따라 전력 누수가 발생하여 소비자들 사이에 환불 뽑기 파문이 유발되었습니다.",
        "severity": "high"
      }
    ]
  },
  {
    "id": "iphone-3gs",
    "name": "iPhone 3GS",
    "brand": "Apple",
    "releaseDate": "2009년 6월 (국내 2009년 11월)",
    "price": "역사관 장비 박제",
    "image": "https://images.unsplash.com/photo-1510557880182-3d4d3cba35a5?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "삼성 S5PC100 (600MHz)",
      "display": "3.5인치 감압식 없는 선명한 정전 터치식 TFT",
      "ramStorage": "256MB RAM / 8GB - 32GB 내장",
      "battery": "1,218 mAh 배터리",
      "camera": "3MP 싱글 렌즈 (영상 촬영 가동)",
      "weight": "135g",
      "thickness": "12.3mm (둥글둥글 달걀 그립)",
      "os": "iOS 6.1.6 (추억의 아날로그 가죽 스키오모피즘 매직)"
    },
    "pros": [
      {
        "title": "한국 IT 생태계의 거포 붕괴 기폭제",
        "desc": "당시 폐쇄적 통신사 장벽을 허물어 버리고 모바일과 와이파이, 앱스토어의 찬란한 전성시대를 연 주인공입니다."
      }
    ],
    "cons": [
      {
        "title": "멀티태스킹의 원천적인 불가능",
        "desc": "램이 256MB에 미달하여 음악을 들으면서 사파리 웹 브라우저를 열면 앱이 사방으로 터져 나갔습니다."
      }
    ],
    "controversies": [
      {
        "title": "후면 플라스틱 크랙 실금 사건",
        "desc": "충전 포트 양옆 쥐기 가압 시 하단 플라스틱 하우징이 세월에 의해 무조건 저절로 쪼개지는 파손 불량이 광범위하게 기인했습니다.",
        "severity": "medium"
      }
    ]
  },
  {
    "id": "iphone-original",
    "name": "iPhone (최초 1세대 2G)",
    "brand": "Apple",
    "releaseDate": "2007년 6월",
    "price": "소장 진품 천만 원 매물 호가",
    "image": "https://images.unsplash.com/photo-1510557880182-3d4d3cba35a5?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "삼성 S5L8900 (412MHz)",
      "display": "3.5인치 정전식 LCD 디스플레이 (3대2 레이아웃)",
      "ramStorage": "128MB RAM / 4GB - 16GB Storage",
      "battery": "1,400 mAh 고정형 배터리",
      "camera": "2MP 메인 싱글 (오토포커싱 무)",
      "weight": "135g",
      "thickness": "11.6mm",
      "os": "iPhone OS 1.0 (최초의 OS 탑재)"
    },
    "pros": [
      {
        "title": "스티브 잡스의 패러다임 정립",
        "desc": "스타일러스 팬을 버린 최초의 부드러운 멀티 정전 터치와 스크롤 바운스 백 연출을 모바일에 완결 지었습니다."
      }
    ],
    "cons": [
      {
        "title": "앱 스토어 없음 및 복사/붙여넣기 전무",
        "desc": "발매 초기에는 다른 인앱 소프트웨어를 설치하지 못하고 탑재된 기본 위젯들과 사파리만 가능했습니다."
      }
    ],
    "controversies": [
      {
        "title": "이어폰 단자 극도 함몰 결함",
        "desc": "포트 구멍 헤드를 전격 고유 사선으로 깊게 파놓아 당시 일반 3.5mm 리시버를 끼울 수 없어 젠더 불티 장사를 불렀습니다.",
        "severity": "medium"
      }
    ]
  },
  {
    "id": "galaxy-s26-ultra",
    "name": "Galaxy S26 Ultra",
    "brand": "Samsung",
    "releaseDate": "2026년 2월",
    "price": "185만원~",
    "image": "https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "Snapdragon 8 Gen 5 for Galaxy (3nm 최고 전력 최적화)",
      "display": "6.85인치 플랫 Dynamic AMOLED 3X (144Hz 돌파)",
      "ramStorage": "16GB RAM / 256GB - 1TB UFS 4.1",
      "battery": "5,300 mAh (65W 초고속 완충 지원)",
      "camera": "320MP 메인 센서 + 50MP 5배 + 50MP 10배 광학 복귀 + 50MP 초광각",
      "weight": "219g",
      "thickness": "8.1mm (울트라 중 가장 날렵)",
      "os": "Android 16 (One UI 8.0 완벽 구동)"
    },
    "pros": [
      {
        "title": "괴물 스로틀링 해소 칩셋 가 탑재",
        "desc": "발열량이 크던 단점을 극복하고 그래픽 연산 스코어에서 역대 스마트폰 정점에 등극했습니다."
      },
      {
        "title": "대망의 물리 광학 10배 줌 복귀",
        "desc": "인공지능 보정에 실망한 유저 성화에 보답해 초고화소 망원 카메라 기구를 대거 수립 탑재했습니다."
      }
    ],
    "cons": [
      {
        "title": "울트라다움 아이덴티티 '둥글림'",
        "desc": "오래 수호하던 시그니처 직각 모서리를 이번 작에서 라운딩 처리하여 일반 기종처럼 개성을 잃었다는 비판이 있습니다."
      }
    ],
    "controversies": [
      {
        "title": "전량 퀄컴 공급에 의한 폭등 세금",
        "desc": "자체 모바일 AP 수율 파탄 낭설에 질려 해외 의존 스냅드래곤만 독점 채택하며 출시가가 어마무시하게 요동쳤습니다.",
        "severity": "high"
      }
    ]
  },
  {
    "id": "galaxy-s26-plus",
    "name": "Galaxy S26+",
    "brand": "Samsung",
    "releaseDate": "2026년 2월",
    "price": "145만원~",
    "image": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "Snapdragon 8 Gen 5 for Galaxy",
      "display": "6.7인치 Dynamic AMOLED 2X (120Hz)",
      "ramStorage": "12GB RAM / 256GB - 512GB Storage",
      "battery": "4,900 mAh (45W 초고속 충전)",
      "camera": "50MP 메인 + 12MP 3배망원 + 12MP 초광각",
      "weight": "196g",
      "thickness": "7.7mm",
      "os": "Android 16 (One UI 8)"
    },
    "pros": [
      {
        "title": "최고의 밸런스 황금 비율",
        "desc": "울트라의 무거운 단점과 무식한 각짐 없이, 가볍고 슬림한 대화면 조화를 찾는 소비자들의 1선 선택지입니다."
      }
    ],
    "cons": [
      {
        "title": "우려먹기 고착화 카메라 사양",
        "desc": "물리 카메라 서브 인포 렌즈가 S24+ 시절 하드웨어를 한치의 흔들림 없이 수년째 탑재해 빈축을 자아냅니다."
      }
    ],
    "controversies": []
  },
  {
    "id": "galaxy-s26",
    "name": "Galaxy S26",
    "brand": "Samsung",
    "releaseDate": "2026년 2월",
    "price": "120만원~",
    "image": "https://images.unsplash.com/photo-1592899677977-9c10ca588bbd?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "Snapdragon 8 Gen 5 for Galaxy",
      "display": "6.2인치 Dynamic AMOLED 2X (120Hz)",
      "ramStorage": "12GB RAM (드디어 온디바이스 대비 12GB 증강)",
      "battery": "4,000 mAh (25W 일반 충전)",
      "camera": "50MP 메인 + 10MP 3배 망원 + 12MP 초광각",
      "weight": "167g (극강의 가벼움)",
      "thickness": "7.6mm",
      "os": "Android 16 (One UI 8)"
    },
    "pros": [
      {
        "title": "드디어 탑재된 12GB 램 기본형",
        "desc": "드디어 8GB의 마수에서 벗어나 대폭 인공지능 멀티태스킹 최적 규격을 탑재했습니다."
      }
    ],
    "cons": [
      {
        "title": "구시대적인 25W 충전 제자리걸음",
        "desc": "여전히 유선 충전 속도가 25W 단계로 통제당해 배터리 완충 소요 속도가 아쉽습니다."
      }
    ],
    "controversies": []
  },
  {
    "id": "galaxy-s25-ultra",
    "name": "Galaxy S25 Ultra",
    "brand": "Samsung",
    "releaseDate": "2025년 1월",
    "price": "172만원~",
    "image": "https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "Snapdragon 8 Gen 4 (8 Elite) for Galaxy (3nm)",
      "display": "6.86인치 Dynamic AMOLED 2X (120Hz 에지 완전 소멸)",
      "ramStorage": "16GB LPDDR5X (매우 여유로운 다중 램 구성) / 256GB - 1TB",
      "battery": "5,000 mAh (45W 고속 지원)",
      "camera": "200MP 메인 + 50MP 초광각 (업그레이드) + 50MP 5배 + 10MP 3배",
      "weight": "219g (확연히 가공 억제)",
      "thickness": "8.2mm",
      "os": "Android 15 (One UI 7.0 최초 시동)"
    },
    "pros": [
      {
        "title": "모서리 둥글림과 219g 압도적 감량",
        "desc": "이전 세대 찌르는 날 선 느낌을 완전히 일소해 울트라 계열 중 극강의 파지 편의성을 달성했습니다."
      },
      {
        "title": "초고화질로 통합된 서브 렌즈",
        "desc": "광각 망원 초인식 렌즈 셋을 50MP 화소로 다수 맞췄습니다."
      }
    ],
    "cons": [
      {
        "title": "전지 물리 사양 수년째 유보",
        "desc": "내장 용량이 10년 넘는 세월 동안 여전히 5000 mAh 플랫 수준으로 유지되는 중입니다."
      }
    ],
    "controversies": []
  },
  {
    "id": "galaxy-s24-ultra",
    "name": "Galaxy S24 Ultra",
    "brand": "Samsung",
    "releaseDate": "2024년 1월",
    "price": "140만원선 (출시가 169만원)",
    "image": "https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "Snapdragon 8 Gen 3 for Galaxy (4nm)",
      "display": "6.8인치 Dynamic AMOLED 2X (120Hz 완벽 플랫)",
      "ramStorage": "12GB RAM / 256GB - 1TB Storage",
      "battery": "5,000 mAh (45W 초고속 충전)",
      "camera": "200MP 메인 + 50MP 5배 망원 + 10MP 3배 + 12MP 초광각",
      "weight": "232g",
      "thickness": "8.6mm",
      "os": "Android 14 (Android 16 업데이트 가용)"
    },
    "pros": [
      {
        "title": "Corning 반사 방지 혁신 글라스",
        "desc": "야외 조명 아래 사방의 주변 빛 반사를 최대 75% 걷어내어 극강의 몰입 명안을 제공합니다."
      },
      {
        "title": "유용한 실시간 온디바이스 번역",
        "desc": "자사 모바일 탑재 AI 탑재로 통화 자동 음성 번역 등을 매끄럽게 보장합니다."
      }
    ],
    "cons": [
      {
        "title": "각지고 육중한 모서리 파지 고난",
        "desc": "네 모서리가 직각 대형 돌기라 장기 조작 시 손바닥 뼈 마디 충격과 결림을 유발합니다."
      }
    ],
    "controversies": [
      {
        "title": "저조도 회색 도트 한지 질감 불량",
        "desc": "어두운 방에서 수정을 위해 단독 회색 조절 화면을 켜면 종이가 물에 젖은 양 그물망 얼룩이 비쳐 리퍼 쟁탈전이 지속됐습니다.",
        "severity": "high"
      }
    ]
  },
  {
    "id": "galaxy-s23-ultra",
    "name": "Galaxy S23 Ultra",
    "brand": "Samsung",
    "releaseDate": "2023년 2월",
    "price": "115만원선 (안정된 메인 감가)",
    "image": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "Snapdragon 8 Gen 2 for Galaxy (TSMC 최상의 전성비)",
      "display": "6.8인치 Dynamic AMOLED 2X (120Hz 에지형 스크린)",
      "ramStorage": "12GB RAM / 256GB - 1TB v",
      "battery": "5,000 mAh (45W 속도 충전)",
      "camera": "200MP 메인 + 12MP 초광각 + 10MP 10배 폴디드 고배율 + 10MP 3배",
      "weight": "233g",
      "thickness": "8.9mm",
      "os": "Android 13 (Android 16 가용)"
    },
    "pros": [
      {
        "title": "역사상 사이다 성능으로 기록된 최고 명기",
        "desc": "GOS 발열 참사를 일으킨 전작들을 완벽 퇴출 수습하며 스냅드래곤 명가 기술의 극대화된 전성비를 완성했습니다."
      },
      {
        "title": "공연 덕질 전용 물리 광학 10배 렌즈",
        "desc": "화소 보간 아닌 물리 다초점 기구 잠망경으로 아이돌 대기석 선명 무빙 직캠 완성 필수로 추대받습니다."
      }
    ],
    "cons": [
      {
        "title": "곡면 설계 엣지 부근 굴절 에러",
        "desc": "양끝 디스플레이가 깎여 있어 강화 기포 필름 수축 들뜸 현상이 악명 높습니다."
      }
    ],
    "controversies": [
      {
        "title": "카메라 셔터 지연 버벅임 폭발",
        "desc": "사진 터치 전송 융합 버틀렉이 심해, 튀는 어린아이나 역동 행동 클릭 시 한템포 뒤늦게 도장이 찍혀 흔들림 참사를 낳았습니다.",
        "severity": "medium"
      }
    ]
  },
  {
    "id": "galaxy-note-20-ultra",
    "name": "Galaxy Note 20 Ultra",
    "brand": "Samsung",
    "releaseDate": "2020년 8월",
    "price": "40만원선 (출시가 145만원)",
    "image": "https://images.unsplash.com/photo-1580910051074-3eb694886505?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "Snapdragon 865+ (7nm 프리미엄)",
      "display": "6.9인치 AMOLED (120Hz 지원)",
      "ramStorage": "12GB RAM / 256GB Storage + MicroSD 슬롯 (마지막 지원 세대)",
      "battery": "4,500 mAh 배터리",
      "camera": "108MP 메인 + 12MP 초광각 + 12MP 5배 줌",
      "weight": "208g",
      "thickness": "8.1mm",
      "os": "Android 10 (One UI 5.1 업데이트 마감)"
    },
    "pros": [
      {
        "title": "마지막 기함 갤럭시 노트의 상징",
        "desc": "여태껏 대체 불가한 미스틱 브론즈 사각 완성 아우라로 영원불멸 펜 수장 명기로 추앙받습니다."
      },
      {
        "title": "MicroSD 카드 외장 확장 용이",
        "desc": "현역에서 전멸한 외장 장비 슬라이드를 1TB까지 우겨 넣을 수 있는 찬스입니다."
      }
    ],
    "cons": [
      {
        "title": "우람한 거대 카메라 범프 '유리 카툭튀'",
        "desc": "카메라 부분이 매우 뚱뚱하게 솟아올라 바닥에 눕히면 지진이 난 양 심각한 덜컹거림이 납니다."
      }
    ],
    "controversies": [
      {
        "title": "에어컨 앞 카메라 하우징 내부 습기 성에",
        "desc": "여름철 도심 속 에어컨 급냉 가속 온도 차 시, 렌즈 안쪽에 물방울이 하얗게 맺혀 물방울 사건으로 불렸습니다.",
        "severity": "high"
      }
    ]
  },
  {
    "id": "galaxy-s2",
    "name": "Galaxy S II",
    "brand": "Samsung",
    "releaseDate": "2011년 4월",
    "price": "추억의 전당 전설 수록",
    "image": "https://images.unsplash.com/photo-1592899677977-9c10ca588bbd?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "삼성 Exynos 4210 Dual-Core (1.2GHz)",
      "display": "4.3인치 Super AMOLED Plus (480x800 대도입)",
      "ramStorage": "1GB RAM / 16GB 내장",
      "battery": "1,650 mAh (착탈 전지)",
      "camera": "8MP 싱글 모션 라이프 카메라",
      "weight": "116g (종이비행기 그 자체)",
      "thickness": "8.9mm",
      "os": "Android 2.3 - 4.1.2 Jelly Bean 대장정"
    },
    "pros": [
      {
        "title": "글로벌 점유 1위 등극 파괴 병기",
        "desc": "타의 추종을 불허하는 초강력 내구성과 극단적 반응 속도로 라이벌 애플을 매섭게 턱밑 추격한 삼족오 명기입니다."
      },
      {
        "title": "자가 수리 수월 착탈식 배터리",
        "desc": "본체 뒷판 플라스틱을 가벽게 뜯어내 배터리를 3초 만에 새것으로 가동 추진했습니다."
      }
    ],
    "cons": [
      {
        "title": "초기 아몰레드 기술 번인 대참사",
        "desc": "푸른색 유기 자외 물질 수명 파탄으로 서너 달만 인터넷 주소창을 띄우면 붉그스름하게 고스트 자국 도장이 찍혔습니다."
      }
    ],
    "controversies": [
      {
        "title": "오줌액정 및 누런 가장자리 보정 리스크",
        "desc": "화면 끝단에 정체불명의 오줌 기운이 얼룩져 삼성 액정 교환 기준 완급 대립을 부추겼습니다.",
        "severity": "high"
      }
    ]
  },
  {
    "id": "galaxy-z-fold-6",
    "name": "Galaxy Z Fold 6",
    "brand": "Samsung",
    "releaseDate": "2024년 7월",
    "price": "220만원~",
    "image": "https://images.unsplash.com/photo-1580910051074-3eb694886505?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "Snapdragon 8 Gen 3 for Galaxy",
      "display": "전면 6.3인치 / 내부 7.6인치 Dynamic AMOLED (120Hz)",
      "ramStorage": "12GB RAM / 256GB - 1TB UFS 4.0",
      "battery": "4,400 mAh",
      "camera": "50MP 메인 + 12MP 초광각 + 10MP 3배",
      "weight": "239g (폴더블 사상 최대 다이어트 완수)",
      "thickness": "접음 12.1mm / 평 5.6mm",
      "os": "Android 14 (Android 16 업데이트 가용)"
    },
    "pros": [
      {
        "title": "완벽하게 수려해진 플랫 각진 디자인",
        "desc": "둥근 비비빅 형태의 힌지 모서리를 탈피하고, 239g으로 비약적 경량화를 획기적으로 일궈냈습니다."
      }
    ],
    "cons": [
      {
        "title": "진열장 우려먹기 성능 카메라 서브",
        "desc": "비싼 폰값에 버무려지지 못하게, 망원 렌즈 센서가 수년 전 화소를 영구 반복 재활용 중이라 지탄을 받았습니다."
      }
    ],
    "controversies": [
      {
        "title": "비인증 어댑터 미전류 피막 도색 파괴",
        "desc": "일부 기기 충전 케이블 접지 불안시 모서리 매트 전도 피막 레이어가 저절로 버짐 생기듯 은빛 껍데기로 이탈되는 불량 시비가 번졌습니다.",
        "severity": "medium"
      }
    ]
  },
  {
    "id": "galaxy-z-flip-6",
    "name": "Galaxy Z Flip 6",
    "brand": "Samsung",
    "releaseDate": "2024년 7월",
    "price": "148만원~",
    "image": "https://images.unsplash.com/photo-1592899677977-9c10ca588bbd?auto=format&fit=crop&q=80&w=400",
    "specs": {
      "processor": "Snapdragon 8 Gen 3 for Galaxy",
      "display": "커버 3.4인치 / 메인 6.7인치 (120Hz OLED)",
      "ramStorage": "12GB RAM (드디어 플립 계열 최초 12GB 채택!)",
      "battery": "4,000 mAh (배터리 보강 수완)",
      "camera": "50MP 메인 + 12MP 초광각",
      "weight": "187g",
      "thickness": "접음 14.9mm / 평 6.9mm",
      "os": "Android 14 (Android 16 업데이트 수용)"
    },
    "pros": [
      {
        "title": "베이퍼 챔버 방열판 최초 탑재!",
        "desc": "전작 소형 방열에 시달리던 구조를 개보수하여 쓰로틀링과 극심한 부글부글 열화가 전방면 해소됐습니다."
      }
    ],
    "cons": [
      {
        "title": "여전히 부재인 물리 전용 줌 기어",
        "desc": "화면 뒤편 듀얼 렌즈 한계로 확대 인물 스냅샷을 디지털 보정 크롭에만 온전히 구속 당합니다."
      }
    ],
    "controversies": []
  }
]
