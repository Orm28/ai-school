const choices = [{word:"milk",p:.7},{word:"fish",p:.3}];
console.log(choices.sort((a,b)=>b.p-a.p)[0].word);
