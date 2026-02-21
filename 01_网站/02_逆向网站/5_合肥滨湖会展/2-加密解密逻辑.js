
// 引入加密解密库
var encryptJS = require("crypto-js");

// 全局参数
var Zt = "$shanghaidianqi$";
var Vt = "2023050814260000";

// 参数加密逻辑
function fn_encrypt(Xe) {
    var ot = encryptJS.enc.Utf8.parse(Zt)
      , Kt = encryptJS.enc.Utf8.parse(Vt)
      , kt = encryptJS.AES.encrypt(JSON.stringify(Xe), ot, {
        iv: Kt,
        mode: encryptJS.mode.CBC,
        padding: encryptJS.pad.Pkcs7
    });
    return kt.toString()
}

// 解密逻辑
function fn_decerypt(Xe) {
    var ot = encryptJS.enc.Utf8.parse(Zt)
      , Kt = encryptJS.enc.Utf8.parse(Vt)
      , kt = encryptJS.AES.decrypt(Xe, ot, {
        iv: Kt,
        mode: encryptJS.mode.CBC,
        padding: encryptJS.pad.Pkcs7
    })
      , yr = kt.toString(encryptJS.enc.Utf8);
    return yr.toString()
}