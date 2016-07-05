## 环境配置

> 最低系统要求为**Android 11**。

详见[Unity官网集成指南](https://unityads.unity3d.com/help/monetization/integration-guide-android).

### Eclipse

请在[Unity GitHub](https://github.com/Applifier/unity-ads-sdk)下载最新的aar格式的SDK文件,自行解压并合并文件到工程.

###  AndroidStudio 

我们已经将通过测试的相关SDK文件托管在GitHub上,开发者可以通过简单gradle配置自动获取相关依赖库文件.

1. 在`build.gradle`中的project配置中加入`repositories`信息，可以参考 **[build.gradle][global-gradle]** 的**第22-24行**

```gradle
repositories {
    maven {
        url 'https://raw.githubusercontent.com/uc-union/union-ads-maven-repository/master'
    }
}
```

2. 添加`dependencies`依赖（通常是在`app/build.gradle`中定义），可以参考 **[app/build.gradle][app-gradle]** 的**第44行**

```gradle
dependencies {
    compile 'com.unity3d.ads:unity-ads:1.5.6'
}
```


[global-gradle]: https://github.com/uc-union/union-ads-sdk-demo/blob/master/build.gradle#L22
[app-gradle]: https://github.com/uc-union/union-ads-sdk-demo/blob/master/app/build.gradle#L44
