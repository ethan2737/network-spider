var CryptoJS = require("crypto-js");

// 原函数a()，通过测试是一个标准的md5算法，所以直接写即可
// 如果继续抠代码，需要浪费很多时间
function md5(s){
    return CryptoJS.MD5(s).toString()
}

function fn() {
    var e = Date.now().toString();
    return {
        code: md5(e + "9527" + e.substr(0, 6)),
        timestamp: e,
    }
}

// var param = fn();
// console.log(param)