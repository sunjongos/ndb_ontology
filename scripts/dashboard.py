import json
import sys
from neo4j import GraphDatabase

# 인코딩 설정 (윈도우 환경 이모지 및 한글 깨짐 방지)
try:
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())
except Exception:
    pass

def generate_ontology_dashboard():
    print("🌐 온톨로지 시각화 대시보드 생성 중...")
    
    import os
    from dotenv import load_dotenv
    load_dotenv()
    
    neo4j_uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    neo4j_user = os.getenv("NEO4J_USER", "neo4j")
    neo4j_pass = os.getenv("NEO4J_PASSWORD", "")
    
    driver = GraphDatabase.driver(neo4j_uri, auth=(neo4j_user, neo4j_pass))
    nodes = []
    edges = []
    
    with driver.session() as session:
        # 노드와 관계 가져오기 (최대 300개로 제한하여 성능 최적화)
        query = """
        MATCH (n)-[r]->(m)
        RETURN n.name AS source, m.name AS target, type(r) AS rel_type, n.label AS source_label, m.label AS target_label
        LIMIT 300
        """
        result = session.run(query)
        
        node_set = set()
        for record in result:
            source = record["source"]
            target = record["target"]
            
            if source not in node_set:
                nodes.append({"id": source, "label": source, "group": record["source_label"] or "Knowledge"})
                node_set.add(source)
            if target not in node_set:
                nodes.append({"id": target, "label": target, "group": record["target_label"] or "Knowledge"})
                node_set.add(target)
                
            edges.append({"from": source, "to": target, "label": record["rel_type"]})

    # HTML 템플릿 (Vis.js 활용)
    html_template = f"""
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <title>NDB Ontology Intelligence Dashboard</title>
        <script type="text/javascript" src="https://unpkg.com/vis-network/standalone/umd/vis-network.min.js"></script>
        <style>
            body {{ background-color: #0f172a; color: white; font-family: 'Inter', sans-serif; margin: 0; overflow: hidden; }}
            #mynetwork {{ width: 100vw; height: 100vh; background-color: #0f172a; }}
            .header {{ position: absolute; top: 20px; left: 20px; z-index: 10; pointer-events: none; }}
            .header h1 {{ margin: 0; font-size: 24px; color: #38bdf8; text-shadow: 0 0 10px rgba(56, 189, 248, 0.5); }}
            .header p {{ margin: 5px 0; color: #94a3b8; }}
            .stats {{ position: absolute; bottom: 20px; right: 20px; background: rgba(30, 41, 59, 0.8); padding: 15px; border-radius: 12px; border: 1px solid #334155; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>🧠 NDB Ontology Intelligence</h1>
            <p>Luca Self-Evolving Knowledge Graph v2.0</p>
        </div>
        <div id="mynetwork"></div>
        <div class="stats">
            <div>Nodes: {len(nodes)}</div>
            <div>Relationships: {len(edges)}</div>
        </div>
        <script>
            const nodes = new vis.DataSet({json.dumps(nodes)});
            const edges = new vis.DataSet({json.dumps(edges)});
            const container = document.getElementById('mynetwork');
            const data = {{ nodes: nodes, edges: edges }};
            const options = {{
                nodes: {{
                    shape: 'dot', size: 20, font: {{ color: '#e2e8f0', size: 14 }},
                    borderWidth: 2, shadow: true
                }},
                edges: {{
                    width: 2, color: {{ color: '#475569', highlight: '#38bdf8' }},
                    arrows: {{ to: {{ enabled: true, scaleFactor: 0.5 }} }},
                    smooth: {{ type: 'continuous' }}
                }},
                groups: {{
                    Knowledge: {{ color: {{ background: '#38bdf8', border: '#0ea5e9' }} }},
                    Strategy: {{ color: {{ background: '#f43f5e', border: '#e11d48' }} }},
                    Decision: {{ color: {{ background: '#10b981', border: '#059669' }} }}
                }},
                physics: {{
                    forceAtlas2Based: {{ gravitationalConstant: -50, centralGravity: 0.01, springLength: 100, springConstant: 0.08 }},
                    maxVelocity: 50, solver: 'forceAtlas2Based', timestep: 0.35, stabilization: {{ iterations: 150 }}
                }}
            }};
            const network = new vis.Network(container, data, options);
        </script>
    </body>
    </html>
    """
    
    output_path = r'C:\Users\sunjo\Desktop\luca 연구자동화에이전트\NDB_Ontology_Dashboard.html'
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html_template)
    
    print(f"✅ 대시보드 생성 완료: {output_path}")
    driver.close()

if __name__ == "__main__":
    generate_ontology_dashboard()
