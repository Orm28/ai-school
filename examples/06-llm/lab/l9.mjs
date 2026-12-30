try { throw new Error("Simulated timeout"); }
catch (error) { console.log("Try again later:",error.message); }
