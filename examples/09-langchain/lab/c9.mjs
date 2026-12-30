import {ChatPromptTemplate} from "@langchain/core/prompts";
import {ChatOpenAI} from "@langchain/openai";
import {StringOutputParser} from "@langchain/core/output_parsers";
const prompt=ChatPromptTemplate.fromMessages([["system","Answer in Hebrew"],["human","Explain {topic} in one sentence"]]);
const chain=prompt.pipe(new ChatOpenAI({model:process.env.OPENAI_MODEL})).pipe(new StringOutputParser());
const result=await chain.invoke({topic:"API"});
console.log(typeof result,result);
