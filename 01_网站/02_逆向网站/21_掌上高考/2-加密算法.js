
// 导入加密库
var cryptoJS = require("crypto-js");

// 补充md5算法
function md5(s){
    return cryptoJS.MD5(s).toString();
}

// signsafe 参数加密算法


function w(key) {
    var t = {
    "SIGN": "D23ABC@#56",
    "str": key
    }
    var {SIGN: t, str: n} = t
      , n = (n = decodeURI(n),
    cryptoJS.HmacSHA1(cryptoJS.enc.Utf8.parse(n), t));
    t = cryptoJS.enc.Base64.stringify(n).toString();
    return md5(t)
}

// 测试代码

// var ret = w();
// console.log(ret)