import {Document} from "@langchain/core/documents";
const d=new Document({pageContent:"Library closes at 18:00",metadata:{source:"A",page:1}});
console.log(d.pageContent,d.metadata.source);
