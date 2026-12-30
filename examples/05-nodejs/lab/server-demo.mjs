import express from "express";
const app=express();
app.use(express.json());
app.get("/health",(req,res)=>res.json({ok:true}));
app.post("/echo",(req,res)=>res.json({received:req.body}));
app.listen(3000,"127.0.0.1",()=>console.log("http://127.0.0.1:3000"));
