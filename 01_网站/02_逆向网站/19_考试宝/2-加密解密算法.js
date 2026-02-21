var CryptoJS = require("crypto-js");

// 请求头sign算法
function md5(text){
    return CryptoJS.MD5(text).toString()
}

function sign_(){
    let n = (new Date).getTime();
    let o = "12b6bb84e093532fb72b4d65fec3f00b";
    let c = "eb528ec8-5ad0-4905-8022-103f989e378a";
    let r = "/questions/lists";
    let h = md5(o + c + r + n + o);
    let TimeStamp = n;
    let Sign = h
    return headers = {
        TimeStamp:TimeStamp + "",
        Sign:Sign
    }
}

// 响应内容解密
function decrytp_data(e) {
    // t的值正常应该请求接口https://www.kaoshibao.com/api/system/setPassphrase 获取
    let t = "MSMWEbsAkPmxv6A8zX6TmI==";
    var n = CryptoJS.enc.Utf8.parse(t);
    return CryptoJS.TripleDES.decrypt({
        ciphertext: CryptoJS.enc.Base64.parse(e)
    }, n, {
        mode: CryptoJS.mode.ECB,
        padding: CryptoJS.pad.Pkcs7
    }).toString(CryptoJS.enc.Utf8)
}
