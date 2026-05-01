# NDB Ontology Reasoning Skill v1.0.0

이 스킬은 남양주 백병원(NDB)의 **삼위일체 메모리(Port 5050, Obsidian, Neo4j)**를 통합하여 고차원적 의사결정을 지원하는 루카의 '전략적 두뇌'입니다.

## 🌟 핵심 추론 매커니즘 (Tripartite Reasoning)

1. **Neo4j (Relationship Inference)**: 
   - 지식 간의 다단계 연결(N-step relationships)을 추적하여 숨겨진 리스크와 기회를 포착합니다.
   - 예: "장비 도입" -> "유지보수비 상승" -> "단기 유동성 악화" 경로 감지.

2. **Port 5050 (Live Context)**:
   - 다른 에이전트들이 실시간으로 수집한 최신 시장 트렌드와 작업 피드백을 즉시 반영합니다.
   - 공유 메모리에 저장된 '실시간 교훈'을 추론의 근거로 사용합니다.

3. **Obsidian (Detailed Knowledge)**:
   - LLM-Wiki 형식으로 저장된 심층 연구 자료와 과거 경영 지침을 텍스트 기반으로 정밀 분석합니다.

## 🛠️ 주요 기능 (Functions)

- **`analyze_decision(issue)`**: 안건에 대해 삼위일체 메모리를 교차 검증하여 최적의 제안을 도출합니다.
- **`trace_risk_path(target)`**: 특정 노드와 연결된 잠재적 리스크 경로를 시각화하고 경고합니다.
- **`evolve_knowledge()`**: 작업 종료 후 습득한 지식을 온톨로지와 공유 메모리에 자동 전파합니다.

## 📖 사용 가이드
사용자가 `/ndb_strategy` 또는 `/ndb_reasoning` 명령을 내리면, 이 스킬이 활성화되어 Neo4j와 5050 메모리를 먼저 탐색한 후 답변을 생성합니다.

---
**Axiom**: "데이터가 없는 직관은 위험하고, 직관이 없는 데이터는 쓸모없다. 루카는 온톨로지로 두 가지를 결합한다."
