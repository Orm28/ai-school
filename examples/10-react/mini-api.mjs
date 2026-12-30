import {createServer} from "node:http";
const server=createServer(async (req,res)=>{
 res.setHeader("Content-Type","application/json; charset=utf-8");
 if(req.method!=="POST"||req.url!=="/api/ask"){res.writeHead(404);return res.end(JSON.stringify({error:"Not found"}))}
 try{
   let raw=""; for await(const chunk of req){raw+=chunk;if(raw.length>10000){res.writeHead(413);return res.end(JSON.stringify({error:"Too large"}))}}
   const data=JSON.parse(raw);
   if(typeof data.question!=="string"){res.writeHead(400);return res.end(JSON.stringify({error:"Bad question"}))}
   const q=data.question;
   const answer=/שעות|פתוח|פתיחה|מתי|סגירה/.test(q)?"הספרייה פתוחה בין 09:00 ל-18:00":/ספרים|לשאול/.test(q)?"אפשר לשאול עד שלושה ספרים":/אינטרנט|wifi|wi-fi/i.test(q)?"בספרייה יש Wi-Fi חינם":"אין מספיק מידע";
   res.end(JSON.stringify({answer,mode:"mock",sources:[]}));
 }catch{res.writeHead(400);res.end(JSON.stringify({error:"Invalid JSON"}))}
});
server.listen(3000,"127.0.0.1",()=>console.log("Mock API on http://127.0.0.1:3000"));
