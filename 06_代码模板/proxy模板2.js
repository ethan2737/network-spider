// 数组代理器封装
function get_environment(proxy_array) {
    for(let i=0; i<proxy_array.length; i++) {
        handler = '{ \n' +
            'get: function(target, property, receiver) { \n' +
            'console.log("方法:", "get ", "对象:", ' +
            '"'+ proxy_array[i] + '", ' +
            '" 属性:", property, ' +
            '" 属性类型:", ' + 'typeof property, ' +
            '" 属性值类型:", typeof target[property]); \n' +
            // 'if (typeof target[property] == "undefined"){debugger}' + // 如果属性为undefined就断住
            ' return target[property]; \n' +
            '}, \n' +
            'set: function(target, property, value, receiver) { \n' +
            'console.log("方法:", "set ", "对象:", ' +
            '"'+ proxy_array[i] + '", ' +
            '" 属性:", property, ' +
            '" 属性类型:", ' + 'typeof property, ' +
            '" 属性值类型:", typeof target[property]); \n' +
            ' return Reflect.set(...arguments); \n' +
            '} \n' + ' }'

        eval('try{\n' + proxy_array[i] + ';\n' +
        proxy_array[i] + '= new Proxy(' + proxy_array[i] + ',' + handler + ')}catch(e){\n' +
        proxy_array[i] + '={};\n' + proxy_array[i] + '=new Proxy(' + proxy_array[i] + ',' + handler +')}')
        }
    }

proxy_array = ['window', 'document', 'location', 'navigator', 'history', 'screen']
global.window = global;
// 脚本执行后，需要补充的内容要卸载方法调用之前，就是写在这里

get_environment(proxy_array);