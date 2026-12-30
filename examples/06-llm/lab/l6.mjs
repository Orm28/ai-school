import OpenAI from "openai";
const client = new OpenAI();
const model = process.env.OPENAI_MODEL;
const r=await client.chat.completions.create({model,messages:[{role:"user",content:"Say hello in Hebrew"}]});
console.log(r.choices[0].message.content);
