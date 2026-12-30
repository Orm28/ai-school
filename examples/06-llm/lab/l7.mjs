import OpenAI from "openai";
const client = new OpenAI();
const model = process.env.OPENAI_MODEL;
const r=await client.chat.completions.create({model,messages:[{role:"user",content:"My name is Dana"},{role:"assistant",content:"Hello Dana"},{role:"user",content:"What is my name?"}]});
console.log(r.choices[0].message.content);
