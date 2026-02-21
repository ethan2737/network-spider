// 拼装 dom / bom / core 等文件夹中组合好的代码

const {readBomJScode} = require("./bom/groups");
const {readCoreJScode} = require("./core/groups");
const {readDomJScode} = require("./dom/groups");


function readBrowserJSCode(){
    let jsCode = "";
    jsCode += readCoreJScode() + "\n\r\n\r"; // 先读核心，再读BOM 再读DOM
    jsCode += readBomJScode() + "\n\r\n\r";
    jsCode += readDomJScode() + "\n\r\n\r";
    return jsCode
}

module.exports = {
    readBrowserJSCode
}