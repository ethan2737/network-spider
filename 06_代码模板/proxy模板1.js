
// 对象代理
function obj_proxy(obj, name){
    return new Proxy(obj, {
        get(target, pro, rece){
            var val = Reflect.get(target, pro, rece);
            console.log("从对象：",  name, "\t\t获取属性：", pro, "\t\t该属性的值：", val);
            // 这里不能使用模板字符串或者拼接字符串，会出现symbol报错，因为不支持隐形转换，所以使用多参数传递
            if (typeof val == 'object'){
                return obj_proxy(val, pro);
            } else if(typeof val == 'function'){
                return func_proxy(val, pro);
            }
            return val;
        },
        set(target, pro, val, rece){
            console.log("向对象：",  name, "\t\t设置属性：", pro, "\t\t该属性的值：", val);
            Reflect.set(target, pro, val, rece);
        }
    });
}
// 函数代理
function func_proxy(func, name){
    return new Proxy(func, {
        apply(target, thisArg, arg_list){
             var ret = Reflect.apply(target, thisArg, arg_list);
             console.log("调用函数：" + name + "\t\t函数的返回值：", ret);
             if (typeof ret == 'object'){
                return obj_proxy(ret, name+"的返回值");
             } else if(typeof ret == 'function'){
                return func_proxy(ret, name+"的返回值");
             }
             return ret;
        }
    })
}

// 挂载代理
global.window = obj_proxy(globalThis, "window")
var document = obj_proxy({}, "document")
var location = obj_proxy({}, "location")
var navigator = obj_proxy({}, "navigator")
var history = obj_proxy({}, "history")
var screen = obj_proxy({}, "screen")
window.document = document
window.location = location
window.navigator = navigator
window.history = history
window.screen = screen

// 解决程序出结果了不终止
setInterval = function(){};
setTimeout = function(){};