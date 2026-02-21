
// 拼装target文件夹内所有的JS文件，最终提供给main文件执行


var fs = require("fs");

const js_files = [
    "start.js",
    "target.js",
    "result.js"
]


function readTargetJScode(){
    let js_code = "";
    for (let i = 0; i < js_files.length; i++){
        // __dirname 自动找到文件默认存在的文件夹，绝对路径
        js_code += fs.readFileSync(__dirname+"/"+js_files[i], {encoding:"utf-8"})
    }
    return js_code
}

module.exports = {
    readTargetJScode
}
