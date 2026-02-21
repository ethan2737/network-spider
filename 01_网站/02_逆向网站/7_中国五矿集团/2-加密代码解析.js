

// 导入加密库
var JSEncrypt = require("node-encrypt-js");
var crypto = require("crypto"); // node-js自带的库，不用安装

// 扣出加密逻辑的关键代码

//补充my_md5函数，并且需要导入 crypto 库 才可以使用md5
function my_md5(s){
    // 使用方法
    return crypto.createHash("md5").update(s).digest("hex");
    // 创建一个md5的算法，把要加密的内容 s 更新进入，最后输出经过计算的 hex 值
}

function fn(e, r) { // e是明文参数 字典object类型    r是公钥
    var t = new JSEncrypt();
    t.setPublicKey(r),
    a = m(m({}, e), {}, {
        // m 是如何处理的？
        /*当遇见类似如下特征的代码   x(x({}，x({}，obj))，obj);
        那么它的作用就是在合并对象

        这是 e 传入 m 之前的参数内容：
        businessClassfication:"",
        dwmc:"",
        inviteMethod:"",
        lx:"ZBGG",
        mc:"",
        pageIndex:3
        *
        *
        然后 m 对 e 和 sign 还有 timeStamp 进行了合并，m 执行后的参数

        businessClassfication:"",
        dwmc:"",
        inviteMethod:"",
        lx:"ZBGG",
        mc:"",
        pageIndex:3,
        sign:"27312f2a08cb5803291cb339e88b4fb4",
        timeStamp:1749505941220
        * */

        //sign: B()(JSON.stringify(e)),  // 看到sign的时候，就要猜到 md5或者sha1-256系列加密
        // B()()  这里逻辑是自运行函数，而B()是一个整体，他运行后返回的就是一个函数，在控制台出入B()运行后，就是一个md5的函数
        // 记住一个测试逻辑 输入B()("123456"),输出的结果是"e10abc....."开头的，必是md5无疑了
        // 所以，上面这行代码中的B()就可以改成 md5 函数，然后，fn的外面自己补充一个md5的函数
        sign: my_md5(JSON.stringify(e)),
        timeStamp: +new Date // 获取时间戳，也可以改写成 new Date().getTiem()
    }),

        //  既然 m 是在做合并对象，我们的程序没必要写的这么复杂，改写一下
        //  就是相当于把生成的结果放入e这个对象中么
        e.sign = my_md5(JSON.stringify(e));
        e.timeStamp = new Date().getTiem();

        // 这样改写后，就不需要那个 变量 a 了

    var s = t.encryptLong(JSON.stringify(e))  // 然后把 a 换成 e 就可以了

    // 而这个 s 最终要传入 param 中作为请求的参数 ，所以在这里直接处理成json字符串，就不用在Python那边处理了
    return JSON.stringify({
        param:s
    });
}



