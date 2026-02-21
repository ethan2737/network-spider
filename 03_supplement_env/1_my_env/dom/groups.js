var fs = require("fs");

const js_files = [
    "document.js"
]


function readDomJScode(){
    let js_code = "";
    for (let i = 0; i < js_files.length; i++){
        // __dirname 自动找到文件默认存在的文件夹，绝对路径
        js_code += fs.readFileSync(__dirname+"/"+js_files[i], {encoding:"utf-8"})
        js_code += "\n\r\n\r"
    }
    return js_code
}

module.exports = {
    readDomJScode
}
