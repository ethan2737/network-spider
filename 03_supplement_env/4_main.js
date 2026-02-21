
// 整体程序入口
const {VM, VMScript} = require("vm2");
const {readBrowserJSCode} = require("./1_my_env/groups");
const {readTargetJScode} = require("./2_target/groups");
// 1. 把所有的代码拼装在一起
let jsCode = ";;;;;;debugger;;;;;;\n\r";
jsCode += readBrowserJSCode();
jsCode += "\n\r\n\r";
jsCode += "\n\r;;;;;debugger;;;;;\n\r";
jsCode += readTargetJScode();
jsCode += "\n\r;;;;;;;;debugger;;;;;;;";

// 2. 需要一个沙箱环境，作用是使我们的代码与node环境做隔离，暂时采用 vm2
// 在项目根目录安装沙箱 npm install vm2
const vm = new VM();
const script = new VMScript(jsCode) // 运行我们的代码
const ret = vm.run(script)
console.log(ret)

