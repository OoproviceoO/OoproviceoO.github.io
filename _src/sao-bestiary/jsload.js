global.window={};
for (const f of process.argv.slice(2)) require(require('path').resolve(f));
console.log(JSON.stringify(window));
