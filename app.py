"""
AI Research Suite - All-in-One AI Research & Document Platform
合并了8个研究文档相关项目
"""
import os
import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List
import uvicorn
from openai import OpenAI

app = FastAPI(
    title="AI Research Suite",
    description="All-in-one AI research - Q&A, Knowledge Base, Surveys, Contracts, Landing Pages & More"
)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", os.getenv("DEEPSEEK_API_KEY")))

# ============ 研究类型 ============
class ResearchType(str):
    QA = "qa"
    KNOWLEDGE = "knowledge"
    CASE_STUDY = "case_study"
    LANDING_PAGE = "landing_page"
    SURVEY = "survey"
    SURVEY_ANALYSIS = "survey_analysis"
    CONTRACT_DRAFT = "contract_draft"
    CONTRACT_REVIEW = "contract_review"

# ============ 问答系统 ============
class QARequest(BaseModel):
    question: str
    context: str
    detail_level: str = "medium"

@app.post("/api/qa/answer")
async def answer_question(request: QARequest):
    """Q&A based on context"""
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "system", "content": "Answer accurately based on the provided context."},
                  {"role": "user", "content": f"Context:\n{request.context}\n\nQuestion:\n{request.question}"}],
        response_format={"type": "json_object"},
        max_tokens=2000
    )
    result = json.loads(response.choices[0].message.content)
    return {"answer": result.get("answer", ""), "confidence": result.get("confidence", 0.9)}

# ============ 知识库 ============
class KnowledgeRequest(BaseModel):
    question: str
    knowledge_base: str = None
    category: str = "general"

@app.post("/api/knowledge/query")
async def query_knowledge_base(request: KnowledgeRequest):
    """Query knowledge base"""
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": f"Query knowledge base: {request.question}"}],
        response_format={"type": "json_object"},
        max_tokens=1500
    )
    return json.loads(response.choices[0].message.content)

@app.post("/api/knowledge/ingest")
async def ingest_document(content: str, document_type: str = "general"):
    """Ingest document into knowledge base"""
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": f"Extract key information from this {document_type} document:\n{content}"}],
        response_format={"type": "json_object"},
        max_tokens=2000
    )
    return json.loads(response.choices[0].message.content)

# ============ 案例研究 ============
class CaseStudyRequest(BaseModel):
    company: str
    industry: str
    challenge: str
    solution: str
    results: str

@app.post("/api/case-study/generate")
async def generate_case_study(request: CaseStudyRequest):
    """Generate case study"""
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "system", "content": "You are a business case study expert."},
                  {"role": "user", "content": f"Create case study: {request.company} in {request.industry}. Challenge: {request.challenge}. Solution: {request.solution}. Results: {request.results}"}],
        response_format={"type": "json_object"},
        max_tokens=2500
    )
    return json.loads(response.choices[0].message.content)

# ============ 落地页 ============
class LandingPageRequest(BaseModel):
    product_name: str
    product_description: str
    target_audience: str
    goal: str = "conversion"
    key_benefits: List[str]

@app.post("/api/landing-page/generate")
async def generate_landing_page(request: LandingPageRequest):
    """Generate landing page"""
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "system", "content": "You are a conversion rate optimization expert."},
                  {"role": "user", "content": f"Create landing page for {request.product_name}. Audience: {request.target_audience}. Goal: {request.goal}. Benefits: {request.key_benefits}"}],
        response_format={"type": "json_object"},
        max_tokens=2500
    )
    result = json.loads(response.choices[0].message.content)
    return {"landing_page": result}

@app.post("/api/landing-page/ab-test")
async def ab_test_variants(product_name: str, description: str, audiences: List[str]):
    """Generate A/B test variants"""
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": f"Create A/B test variants for {product_name}: {description}. Audiences: {audiences}"}],
        response_format={"type": "json_object"},
        max_tokens=2000
    )
    return json.loads(response.choices[0].message.content)

# ============ 问卷调查 ============
class SurveyRequest(BaseModel):
    topic: str
    target_audience: str
    num_questions: int = 10
    question_types: List[str] = None

@app.post("/api/survey/generate")
async def generate_survey(request: SurveyRequest):
    """Generate survey"""
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": f"Create survey about {request.topic} for {request.target_audience}"}],
        response_format={"type": "json_object"},
        max_tokens=2000
    )
    return json.loads(response.choices[0].message.content)

class SurveyAnalysisRequest(BaseModel):
    survey_title: str
    responses: List[dict]

@app.post("/api/survey/analyze")
async def analyze_survey(request: SurveyAnalysisRequest):
    """Analyze survey responses"""
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": f"Analyze survey: {request.survey_title}. Responses: {json.dumps(request.responses)}"}],
        response_format={"type": "json_object"},
        max_tokens=2000
    )
    return json.loads(response.choices[0].message.content)

# ============ 合同 ============
class ContractDraftRequest(BaseModel):
    contract_type: str  # nda, employment, service, partnership
    parties: List[str]
    terms: dict

@app.post("/api/contract/draft")
async def draft_contract(request: ContractDraftRequest):
    """Draft legal contract"""
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "system", "content": "You are a legal document expert."},
                  {"role": "user", "content": f"Draft {request.contract_type} contract for {request.parties}: {json.dumps(request.terms)}"}],
        response_format={"type": "json_object"},
        max_tokens=3000
    )
    return json.loads(response.choices[0].message.content)

class ContractReviewRequest(BaseModel):
    contract_text: str
    review_type: str = "full"

@app.post("/api/contract/review")
async def review_contract(request: ContractReviewRequest):
    """Review legal contract"""
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "system", "content": "You are a legal compliance expert."},
                  {"role": "user", "content": f"Review contract: {request.contract_text[:3000]}"}],
        response_format={"type": "json_object"},
        max_tokens=2500
    )
    return json.loads(response.choices[0].message.content)

# ============ 统一入口 ============
@app.post("/api/research")
async def research(
    research_type: str,
    query: str,
    options: dict = None
):
    """Unified research entry point"""
    handlers = {
        "qa": lambda: answer_question(QARequest(question=query, context=options.get("context", ""))),
        "knowledge": lambda: query_knowledge_base(KnowledgeRequest(question=query)),
        "case_study": lambda: generate_case_study(CaseStudyRequest(**options)),
        "landing_page": lambda: generate_landing_page(LandingPageRequest(**options)),
        "survey": lambda: generate_survey(SurveyRequest(topic=query, **options)),
        "survey_analysis": lambda: analyze_survey(SurveyAnalysisRequest(survey_title=query, **options)),
        "contract_draft": lambda: draft_contract(ContractDraftRequest(**options)),
        "contract_review": lambda: review_contract(ContractReviewRequest(contract_text=query)),
    }
    
    handler = handlers.get(research_type)
    if not handler:
        raise HTTPException(status_code=400, detail=f"Unknown research type: {research_type}")
    
    return await handler()

@app.get("/")
async def root():
    return {
        "service": "AI Research Suite",
        "version": "1.0.0",
        "merged_projects": 8,
        "capabilities": [
            "Q&A System",
            "Knowledge Base Management",
            "Case Study Generation",
            "Landing Page Builder",
            "Survey Generator & Analysis",
            "Contract Drafting & Review"
        ]
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", 8003)))
