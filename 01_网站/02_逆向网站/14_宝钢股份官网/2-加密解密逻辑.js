var CryptoJS = require("crypto-js");

function l(e) {
    for (var n = [], t = Array.of("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"), a = 0; a < e; a++) {
        var c = Math.floor(10 * Math.random());
        n[a] = t[c]
    }
    return n.join("")
}

function s() {
    return parseInt((new Date).getTime() / 1e3)
}

// md5和HmacSHA1的标准算法，不是导入crypto-js库就可直接使用
// 需要手写方法
function md5(s){
    return CryptoJS.MD5(s).toString();
}

function fn_hmac(t, k){
    return CryptoJS.HmacSHA1(t, k).toString();
}

function fn(p){
    var headers = {}
    var n = l(10),
        t = s(),
        a = md5(JSON.stringify(p)).toString(),
        c = "",
        o = "0/56f5cff3cad14853a44782c2c689ab2a",
        i = "13ade1de1eff43ffb821735f352a4148";
    headers["x-nonce"] = n,
    headers["x-date"] = t + "",
    headers["Content-Md5"] = a,
    c = "".concat("POST", "\n").concat('/v1/web/api/content/list?domainId=12', "\nx-user:").concat(o, "\nx-nonce:").concat(n, "\nx-date:").concat(t, "\nContent-Md5:").concat(a, "\n");
    var u = fn_hmac(c, i).toString().toUpperCase();
    headers["x-signature"] = u
    return headers
}


// var param = {"pageNo":3,"pageSize":12,"condition":{"nodeId":436}}
// data = fn(param);
// console.log(data)


