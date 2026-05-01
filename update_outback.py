import sys

def main():
    with open('index.html', 'r', encoding='utf-8') as f:
        content = f.read()

    replacements = [
        # Title
        ('<title>장동현 | (주)한섬 글로벌지원팀 포트폴리오</title>', '<title>장동현 | 다이닝브랜즈그룹 포트폴리오</title>'),
        
        # Color Theme
        ('--gmarket-green: #111827; /* 한섬 다크 테마 적용 */', '--outback-red: #C8102E;'),
        ('.text-accent {\n            color: var(--gmarket-green);\n        }', '.text-accent {\n            color: var(--outback-red);\n        }'),
        ('.bg-accent {\n            background-color: var(--gmarket-green);\n        }', '.bg-accent {\n            background-color: var(--outback-red);\n        }'),
        ('.border-accent {\n            border-color: var(--gmarket-green);\n        }', '.border-accent {\n            border-color: var(--outback-red);\n        }\n\n        .underline-accent {\n            text-decoration-color: var(--outback-red);\n        }'),
        ('.hover\\:text-accent:hover {\n            color: var(--gmarket-green) !important;\n        }', '.hover\\:text-accent:hover {\n            color: var(--outback-red) !important;\n        }'),
        ('class="text-accent underline decoration-1 underline-offset-4"', 'class="text-accent underline decoration-1 underline-offset-4 underline-accent"'),

        # Intro
        ('GLOBAL MARKETING CANDIDATE', 'APP CRM MARKETING CANDIDATE'),
        ('글로벌 리테일 현장 데이터와 타겟 전략을 연결하는<br />\n                    패션 마케팅 실무를 <span\n                        class="underline decoration-1 underline-offset-8 decoration-accent text-accent">담당하고 싶습니다.</span>', '데이터 기반의 코호트 분석과<br />\n                    O2O 연계 CRM 시나리오 설계 <span\n                        class="underline decoration-1 underline-offset-8 decoration-accent text-accent">역량을 보유하고 있습니다.</span>'),
        ('다국적 현장 소통</span>', 'O2O 데이터 연계</span>'),
        ('육육걸즈, 코드그라피 등 40여 개 패션 브랜드의 CRM 캠페인을 단독 운영하며 데이터 기반 글로벌 타겟 마케팅을 경험했습니다. 한섬의 해외 럭셔리 및 컨템포러리 라이프스타일 사업 확장에 도움이 될 수 있다고 생각합니다.', '40여 개 커머스 브랜드의 CRM 캠페인을 운영하며 데이터 기반 타겟 마케팅을 경험했습니다. 아웃백스테이크하우스의 앱 행동 데이터를 분석해 오프라인 매장 방문으로 자연스럽게 연결하는 마케팅 업무를 수행하고 싶습니다.'),

        # CRM Header
        ('02. Performance & CRM Marketing', '02. Performance & CRM'),
        ('자사몰 퍼널 분석 및 CRM 캠페인 고도화', '코호트 분석 및 시나리오 최적화'),

        # CRM Blocks Alt Texts & Captions
        ('alt="Data 1"', 'alt="코호트 정밀 분류 데이터"'),
        ('진성/관심/이탈 3개 행동\n                                지표 기준 정밀 코호트 분류', '진성/관심/이탈 코호트 정밀 분류'),
        
        ('alt="Data 2"', 'alt="피로도 3일 캡 정책 적용 데이터"'),
        ('경쟁사 비교성과 및 재구매율\n                                파악', '피로도 3일 캡 정책 적용'),
        
        ('alt="Data 3"', 'alt="조건부 트리거 동작 화면"'),
        
        ('alt="Data 4"', 'alt="1회 이상 주문 고객 분석"'),

        # CRM Text Block 1
        ('고객 행동 지표를 고려하지 않은 일괄 메시지 발송으로 피로도 누적 문제 발생.', '고객 피로도 누적으로 인한 캠페인 클릭률 및 전환율 저하.'),
        ('행동 코호트를 3개로 분류하고, 동일 고객 대상 3일 내 메시지 중복을 막는 \'피로도 3일 캡\' 정책 적용.', '고객 행동 지표 단위로 코호트를 분류하고, 동일 고객 대상 3일 내 메시지 중복을 막는 \'피로도 3일 캡\' 정책 도입.'),
        ('코호트 분류 및 피로도 캡 정책 적용 후 패션 브랜드 캠페인에서 최고 ROAS 985% 달성.', '정책 적용 후 패션/뷰티 브랜드 캠페인에서 최고 ROAS 985% 달성.'),

        # CRM Text Block 2
        ('퍼널 분석을 통한 이탈 방어 시스템 구축\n                            <span', '조건부 트리거 기반 이탈 방어 시스템 구축\n                            <span'),
        ('자사몰 유입 고객의 절반 이상이 특정 결제 단계에서 이탈하는 병목 현상 파악.', '화면을 가리는 전체 팝업으로 인해 핵심 접점에서 고객 이탈 발생.'),
        ('화면 전체를 가리는 팝업 대신, 이탈 찰나를 캐치하는 조건부 트리거 기반 3단계 넛지 기획.', '이탈 직전 찰나를 캐치하는 조건부 트리거 기반 3단계 넛지(썸네일, 리마인드, 임박 알림) 기획.'),

        # Frontline Headers
        ('오프라인 채널 마케팅 및 현장 오퍼레이션 개선\n            </h2>\n            <p class="text-gray-600 mt-6 max-w-2xl text-sm leading-relaxed font-light break-keep">\n                영어 환경의 매장 및 오프라인 접점에서 고객을 직접 대면하며, 시스템적 사고를 통해 물리적 환경의 운영 비효율을 분석하고 개선한 경험입니다.\n            </p>', '현장 데이터 기반 오퍼레이션 개선\n            </h2>'),
        
        # Frontline Block 1
        ('현장 VOC 데이터를 활용한 오프라인 체험 콘텐츠 기획', '현장 VOC를 활용한 체험형 콘텐츠 기획'),
        ('4,200명 이상의 고객을 대면하며 수집한 현장 VOC와 SNS 트렌드를 바탕으로, 비수기 방어용 \'우드 무드등\' 체험 콘텐츠 기획 및 제안.', '4,200명 이상의 고객을 대면하며 수집한 현장 VOC와 SNS 트렌드를 바탕으로, 비수기 방어용 \'우드 무드등\' 체험 콘텐츠 제안.'),
        ('파트장 승인 후 실행을 보조하여 비수기 12월 방문 고객 전월 대비 약 1,200명 증가함.', '비수기 12월 방문 고객이 전월 대비 약 1,200명 증대되는 성과 거둠.'),

        # Frontline Block 2
        ('물리적 기준선(Red Line) 도입으로 현장 오퍼레이션 개선', '물리적 기준선 도입으로 현장 오퍼레이션 개선'),
        ('100% 영어 환경의 다국적 매장에서 관리자가 냉동식품 재고 보충 시기를 매번 확인해야 하는 비효율 발생.', '다국적 매장에서 관리자가 냉동식품 재고 보충 시기를 매번 확인해야 하는 비효율 발생.'),
        ('재고 확인 효율을 높이기 위해 냉동고에 빨간 테이프로 물리적 기준선(Red Line)을 만들자고 제안 및 도입.', '재고 확인 효율을 높이기 위해 냉동고 내 물리적 기준선(Red Line) 도입 제안.'),
        ('현장에 도입된 후 파트장의 불필요한 현장 순회 동선이 감소함.', '현장 도입 후 관리자의 불필요한 현장 순회 동선이 단축됨.'),

        # AI & Automation
        ('04. AI & Work Productivity', '04. AI & Automation'),
        ('업무 자동화 및 대량 데이터 처리 파이프라인\n                </h2>', '업무 자동화 및 데이터 처리 파이프라인\n                </h2>'),

        # PickPilot Text
        ('개인\n                            프로젝트 · 구축 완료 및 지속 업데이트 중</span>\n                        <span\n                            class="text-[9px] font-inter text-gray-400 border border-gray-100 px-2 py-1 uppercase tracking-wider">Productivity</span>', '개인\n                            프로젝트 · 구축 완료</span>'),
        ('n8n과 API를 연동해 해외 커머스 리뷰를 수집하고, 데이터 타입 충돌 에러를 모듈화 설계로 해결하여 AI 가공 파이프라인 구축.', 'n8n과 API를 연동하여 데이터 수집 및 렌더링 파이프라인을 기획하고 모듈 단위로 분리 구축.'),
        ('해외 트렌드 리서치의 리드타임을 85% 단축. 타겟 국가 시장 조사 및 경쟁사 분석에 활용 가능.', '수작업 2~3일이 소요되던 프로세스를 시스템 1회 구동 수준으로 단축하여 리드타임 85% 축소.'),

        # AI VOC Block
        ('CJ\n                            AX WAVE 교육 과정 내 프로젝트', 'CJ\n                            AX WAVE 교육 과정 프로젝트'),
        ('<strong class="text-black font-inter tracking-wider uppercase text-[11px]">Background &\n                                Goal:</strong>\n                            리콜이나 법적 분쟁 등 치명적 리스크가 포함된 VOC를 수동으로 필터링하는 한계를 개선하기 위해 300건 샘플을 API로 자동 분류 시스템 설계 (교육 과정 내 프로젝트).', '<strong class="text-black font-inter tracking-wider uppercase text-[11px]">Goal:</strong>\n                            300건의 VOC 샘플을 API로 임베딩해 DB에 적재하고 자동 분류 시스템 설계.'),
        ('300건 샘플 기준으로 VOC 자동 분류 실현 가능성 검증. 대량 고객 데이터 분류 업무에 활용 가능함.', '리콜 등 치명적 키워드 감지 시 담당자 우회 로직을 구현하여 대량 데이터 분류 업무 효율 검증.'),

        # Archive
        ('05.\n                    Escalation & Communication', '05. Process & Collaboration'),

        # Footer
        ('HANDSOME GLOBAL SUPPORT TEAM PORTFOLIO', 'DINING BRANDS GROUP APP CRM PORTFOLIO'),
        ('데이터 기반의 정교한 타겟 전략과 글로벌 현장 경험으로,<br />\n                한섬의 마케팅 사업에 도움이 되겠습니다.', '데이터 기반의 정교한 타겟 전략과 O2O 연계 경험으로,<br />\n                다이닝브랜즈그룹의 앱 마케팅 업무에 도움이 되고 싶습니다.'),
        ('2026 DONGHYUN JANG. HANDSOME PORTFOLIO.', '2026 DONGHYUN JANG. DINING BRANDS GROUP PORTFOLIO.')
    ]

    for old, new in replacements:
        if old not in content:
            print(f"WARNING: Could not find '{old[:50]}...'")
        content = content.replace(old, new)

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(content)
        print("Updated successfully.")

if __name__ == '__main__':
    main()
