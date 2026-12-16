TEMA PROJETO
Ingresso, evasão e conclusão de estudantes em instituições públicas de ensino superior no Brasil no ano de 2024. 

OBJETIVO GERAL 
Analisar os padrões de ingresso, evasão e conclusão de estudantes em instituições públicas de ensino superior no Brasil em 2024, 
utilizando os microdados do Censo da Educação Superior (BRASIL,2025a), e desenvolver um agente de dados capaz de responder perguntas e 
apoiar a tomada de decisão com base nesses indicadores.

Ambiente de Desenvolvimento e Pipeline RAG 
Foi utilizado o Anaconda Prompt como ambiente local para desenvolvimento e execução dos componentes do sistema RAG. 
O pipeline foi desenvolvido em Python utilizando:  
• PyPDF para leitura dos documentos;  
• Sentence Transformers para geração de embeddings;  
• ChromaDB como banco vetorial;  
• Google Gemini com chave API como modelo de linguagem. 
• Streamlit como interface visual para apresentação do RAG e filtros.

CONSIDERAÇÕES ÉTICAS 
Esta pesquisa foi desenvolvida exclusivamente com dados secundários provenientes de bases de dados públicas. 
Não foram utilizados, coletados ou divulgados dados pessoais ou sensíveis que possibilitassem a identificação de indivíduos. 
Dessa forma, por não envolver seres humanos de forma direta ou indireta, não houve necessidade de submissão do projeto ao Comitê de Ética em Pesquisa da instituição. 
Todas as fontes de dados empregadas no estudo encontram-se devidamente identificadas e referenciadas na seção de Referências. 

Script correto para rodar o Streamlit e o agente de dados: teste_dashboard.py
No anaconda prompt: streamlit run teste_dashboard.py
