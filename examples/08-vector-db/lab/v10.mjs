import OpenAI from "openai";
const client=new OpenAI();
const r=await client.embeddings.create({model:process.env.OPENAI_EMBED_MODEL,input:"ספרייה חכמה"});
console.log(r.data[0].embedding.length);
