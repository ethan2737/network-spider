
// 导入加密库
var JSEncrypt = require("node-encrypt-js");
var crypto = require("crypto");

// 是标准的md5加密
function my_md5(s){
    return crypto.createHash("md5").update(s).digest("hex");
}

function fn(e, r) { // r 是公钥
    var t = new JSEncrypt();
    t.setPublicKey(r);
    e.sign = my_md5(JSON.stringify(e));
    e.timeStamp = new Date().getTime();
    var s = t.encryptLong(JSON.stringify(e));
    return JSON.stringify({
        param:s
    });
}

//测试代码
// console.log(fn({
//     "businessClassfication": "",
//     "dwmc": "",
//     "inviteMethod": "",
//     "lx": "ZBGG",
//     "mc": "",
//     "pageIndex": "3"
// }, "MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQCnApFGzi5ESEm0FqfCI0rV8eLbQBHtdYlky65lw//CJ0aF39VA1ttM7nD5/8dlUKobT9Y2dzpVTTEbbfgW1l8ehN9l2uKEOxHgQfVXddMR8TW1tWV8TqB848BwXLGFR27KM0i7CtX0/smOfkpSXLc1nJXEpOb6qe5hRO7orAJqpwIDAQAB"))
//
//


