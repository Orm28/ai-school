import {ChatOpenAI} from "@langchain/openai";
const model=new ChatOpenAI({model:process.env.OPENAI_MODEL});
const result=await model.invoke("Explain RAG in simple Hebrew");
console.log(result.content);
