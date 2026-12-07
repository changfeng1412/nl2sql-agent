from langchain.prompts import PromptTemplate
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
from config import MODEL_PATH
from db_meta import get_table_schema

bnb_config = BitsAndBytesConfig(load_in_4bit=True)
tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_PATH, quantization_config=bnb_config, device_map="auto"
)

prompt = PromptTemplate.from_template("""
你是SQL专家。下面是数据库表结构：
{schema}
用户问题：{question}
只输出可执行的 SELECT SQL，不要多余解释。
""")

def generate_sql(question: str):
    schema = get_table_schema()
    text = prompt.format(schema=schema, question=question)
    inputs = tokenizer(text, return_tensors="pt").to("cuda")
    out = model.generate(**inputs, max_new_tokens=200)
    sql = tokenizer.decode(out[0], skip_special_tokens=True)
    return sql
