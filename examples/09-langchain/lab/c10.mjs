import {OpenAIEmbeddings} from "@langchain/openai";
const e=new OpenAIEmbeddings({model:process.env.OPENAI_EMBED_MODEL});
const [doc]=await e.embedDocuments(["ספרייה פתוחה בשמונה"]);
const q=await e.embedQuery("מתי נפתחת הספרייה?");
console.log(doc.length,q.length,doc.length===q.length);
