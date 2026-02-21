var CryptoJS = require("crypto-js");

function _default() {
    var list = ["w", "i", "n", "d", "o", "w", ".", "t", "i", "d"];
    return "00c244ffaeeee507a411d306ed0cf77d"
}


function h_mac_512(text, key) {
    return CryptoJS.HmacSHA512(text, key);
}


function a_default(e, t) {
    // 抠到这一步时，调用函数是HmacSHA512的加密算法
    // 但是如果继续抠下去会非常麻烦，而经过验证是标准的算法，所以可以直接手写算法
    return h_mac_512(e, t).toString()
}


function o_default() {
    let a = {
        "n": 20,
        "codes": {
        "0": "W",
        "1": "l",
        "2": "k",
        "3": "B",
        "4": "Q",
        "5": "g",
        "6": "f",
        "7": "i",
        "8": "i",
        "9": "r",
        "10": "v",
        "11": "6",
        "12": "A",
        "13": "K",
        "14": "N",
        "15": "k",
        "16": "4",
        "17": "L",
        "18": "1",
        "19": "8"
                }
            }
    for (var e = (arguments.length > 0 && void 0 !== arguments[0] ? arguments[0] : "/").toLowerCase(), t = e + e, n = "", i = 0; i < t.length; ++i) {
        var o = t[i].charCodeAt() % a.n;
        n += a.codes[o]
    }
    return n
}


function i_o_default() {
    var e = arguments.length > 1 && void 0 !== arguments[1] ? arguments[1] : {}
      , t = (arguments.length > 0 && void 0 !== arguments[0] ? arguments[0] : "/").toLowerCase()
      , n = JSON.stringify(e).toLowerCase();
    return a_default(t + n, o_default(t)).toLowerCase().substr(8, 20)
}


function u_r_default() {
    var e = arguments.length > 1 && void 0 !== arguments[1] ? arguments[1] : {}
      , t = arguments.length > 2 && void 0 !== arguments[2] ? arguments[2] : ""
      , n = (arguments.length > 0 && void 0 !== arguments[0] ? arguments[0] : "/").toLowerCase()
      , i = JSON.stringify(e).toLowerCase();
    return a_default(n + "pathString" + i + t, o_default(n))
}


function fn_cipher(word,page) {
    let data = {
    "searchKey": word,
    "pageIndex": page,
    "pageSize": 20
    };
    let t = '/api/search/searchmulti';
    let n = "";
    n && (t += (-1 === t.indexOf("?") ? "?" : a.default.options.delimiter || "&") + n), t = t.toLowerCase();
    let i = i_o_default(t, data)
        , u = u_r_default(t, data, _default());
    let headers = {};
    headers["key"] = i;
    headers["value"] = u;
    return headers;
}

