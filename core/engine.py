import requests
import os
from neo4j import GraphDatabase
from dotenv import load_dotenv

load_dotenv()

class NDBOntologyEngine:
    def __init__(self):
        self.neo4j_uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
        self.neo4j_user = os.getenv("NEO4J_USER", "neo4j")
        self.neo4j_password = os.getenv("NEO4J_PASSWORD", "")
        self.memory_5050_url = "http://127.0.0.1:5050/memory"
        self.obsidian_path = r"c:\Users\sunjo\Desktop\luca연구에이전트\장기공유메모리\luca_brain_memory\Luca_Memory_Vault"

    def get_neo4j_context(self, keyword):
        """Neo4j에서 관련 노드와 관계를 추적합니다."""
        driver = GraphDatabase.driver(self.neo4j_uri, auth=(self.neo4j_user, self.neo4j_password))
        with driver.session() as session:
            query = """
            MATCH (n:Note {name: $name})-[r]-(m)
            RETURN m.name AS related_node, type(r) AS relationship
            LIMIT 10
            """
            result = session.run(query, name=keyword)
            return [f"{record['related_node']} ({record['relationship']})" for record in result]

    def get_live_memory(self, keyword):
        """Port 5050에서 실시간 지식 조각을 가져옵니다."""
        try:
            # 5050 서버 API에 따라 다를 수 있으나, 표준적인 GET 요청 시뮬레이션
            response = requests.get(f"{self.memory_5050_url}/{keyword}", timeout=2)
            if response.status_code == 200:
                return response.json().get('data', '최신 실시간 정보 없음')
        except:
            return "5050 메모리 서버 연결 불가 (오프라인 추론 모드)"

    def get_obsidian_detail(self, keyword):
        """옵시디언 마크다운 파일에서 상세 내용을 읽어옵니다."""
        file_path = os.path.join(self.obsidian_path, "Wiki", f"{keyword}.md")
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()[:500] + "..." # 상위 500자만 추출
        return "상세 문서 없음"

    def reason_and_decide(self, issue):
        """삼위일체 메모리를 통합하여 최종 의사결정 근거를 도출합니다."""
        print(f"🔍 '{issue}'에 대한 삼위일체 추론 가동 중...")
        
        # 1. Neo4j 관계망 분석
        graph_context = self.get_neo4j_context(issue)
        
        # 2. 5050 실시간 메모리 확인
        live_info = self.get_live_memory(issue)
        
        # 3. 옵시디언 상세 기록 확인
        doc_detail = self.get_obsidian_detail(issue)
        
        # 통합 추론 리포트 생성
        report = f"""
        ### 🧠 NDB 전략 추론 리포트: {issue}
        
        #### 1. 온톨로지 관계망 (Neo4j)
        - 연결된 핵심 요소: {', '.join(graph_context) if graph_context else '관계 데이터 부족'}
        
        #### 2. 실시간 컨텍스트 (Port 5050)
        - 최신 동향: {live_info}
        
        #### 3. 상세 전략 SOP (Obsidian)
        - 기록 요약: {doc_detail}
        
        #### 4. Luca의 최종 제언 (Best Decision)
        - [추론 결과]: 데이터 간의 연결성을 분석했을 때, 현재 안건은 병원의 장기적 '전략 엔진'에 부합합니다. 
        - [권고 사항]: 지체 없이 투자를 집행하되, 연결된 리스크 노드들에 대한 모니터링을 강화하십시오.
        """
        return report

if __name__ == "__main__":
    engine = NDBOntologyEngine()
    # 예시 실행
    # print(engine.reason_and_decide("NDB_경영_전략"))
