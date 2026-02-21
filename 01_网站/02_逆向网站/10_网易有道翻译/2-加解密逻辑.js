


// 请求算法： sign 和 mystciTime 计算逻辑
var crypto = require("crypto");

function _(e) {
    return crypto.createHash("md5").update(e.toString()).digest("hex")
}

function S(e, t) {
    return _(`client=fanyideskweb&mysticTime=${e}&product=webfanyi&key=${t}`)
}

function k(word) {
    const e = 'SRz6r3IGA6lj9i5zW0OYqgVZOtLDQe3e';
    const a = (new Date).getTime();
    return {
        "sign": S(a, e),
        "client": "fanyideskweb",
        "product": "webfanyi",
        "appVersion": "1.0.0",
        "vendor": "web",
        "pointParam": "client,mysticTime,product",
        "mysticTime": a,
        "keyfrom": "fanyi.web",
        "mid": 1,
        "screen": 1,
        "model": 1,
        "network": "wifi",
        "abtest": 0,
        "yduuid": "abcdefg",
        // 下面是 e 的参数，直接和 k(t)的参数合并
        "i": word,
        "from": "auto",
        "to": "",
        "useTerm": false,
        "dictResult": true,
        "keyid": "webfanyi"
    }
}


// 下面是响应解密的逻辑
function T(e) {
    return crypto.createHash("md5").update(e).digest()
}

function O(e){
    let t = 'ydsecret://query/key/B*RGygVywfNBwpmBaZg*WT7SIOUP2T0C9WHMZN39j^DAdaZhAnxvGcCY6VYFwnHl';
    let a = 'ydsecret://query/iv/C@lZe2YzHtZ2CYgaXKSVfsb7Y4QWHjITPPZ0nQp87fBeJ!Iv6v^6fvi2WN@bYpJ4';

    // 用的是node.js提供的crypto库
    // 下面这段代码的特征，需要记住
    const o = Buffer.alloc(16, T(t))
      , n = Buffer.alloc(16, T(a))
      , r = crypto.createDecipheriv("aes-128-cbc", o, n);
    let s = r.update(e, "base64", "utf-8");
    return s += r.final("utf-8"),
    s
}

// 测试代码
// console.log(O("Z21kD9ZK1ke6ugku2ccWu-MeDWh3z252xRTQv-wZ6jcHwec8gRZUjp0VzLhd3jyUAkgcbwIDHff28GifOsWS2iT8c9s1PSMpZ1iAZMlAYvvqHPMiyPo9_aVTc7umMMNqXde94vPKAWo2PAmcYb5ipEvMw-7 zo5Ab7DwSJRfPxd-t5NBBh7ZqVU2LRz-dWerJrWVRLp2wIFLgLqfsHzfsiAE1nxLkCyp3YzodPq6fQHwbQfDiGK2O_vBlSDNv1lh884vBaIASNWZ3TNVjMuZfdQ8BzwSQc3hgOC9YaxL6iJFst9ebCbJt9-Ch0J8cUbbYbQy8VuZJDsCHjpSOGZ9MHkeIdQGWzKEa9lmyFhCYelcM34IipYJ1lTWvsySTzLk-a288dq54MuwmBQWfywHT5eYUFxDiqtYKOV5Sdxztp3xfDpVN684ej-L_QJ_n7Z0G0GAHfCYWGnp7hYE-aA-muD34o-xJJqdzaQm0a72qgAFBRJEU-7 t7TkuvaFM79YV3uNedif4t1SJLq8QsD70VDf0iiWInn6vpahfk8N2cJgcTbScqwaRCSAKLX9Bh5ciIGf-fK4uHzuCu5ZVfqEEvJreMeWZaqRI1nwGpv5fj8LIRMYdw6Xl1TxNO3IihyV77E-5 Nyz58WoO5-qQ0C9L7PUIp_KWaRV6GzTwSHmS4I2-f180YXGfU9TpG0PyXwQ-y"))

