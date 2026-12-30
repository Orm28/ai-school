import {RecursiveCharacterTextSplitter} from "@langchain/textsplitters";
const splitter=new RecursiveCharacterTextSplitter({chunkSize:25,chunkOverlap:5});
console.log(await splitter.splitText("Dogs are friendly. Cats like sleep. Libraries have books."));
