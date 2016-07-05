## 环境配置

> 最低系统要求为**Android 11**。
> 由于Vungle当前最新版3.3.5有bug,故本版本Union Ads SDK接入使用的Vungle SDK版本是3.3.4.

### Eclipse

由于vungle官网的接入是Eclipse接入,这里不再赘述.详见[Vungle官网SDK开发指南](https://support.vungle.com/hc/zh-cn/sections/200764434-Android)

###  AndroidStudio 

我们已经将通过测试的相关SDK文件托管在GitHub上,开发者可以通过简单gradle配置自动获取相关依赖库文件.

1. 在`build.gradle`中的project配置中加入`repositories`信息，可以参考 **[build.gradle][global-gradle]**

```gradle
repositories {
    maven {
        url 'https://raw.githubusercontent.com/uc-union/union-ads-maven-repository/master'
    }
}
```

2. 添加`dependencies`依赖（通常是在`app/build.gradle`中定义），可以参考 **[app/build.gradle][app-gradle]**
```gradle
dependencies {
    compile 'com.vungle:vungle-ads:3.3.4'
}
```

3. 在`AndroidManifest.xml`中添加下述内容,详情见**[AndroidManifest.xml][app-android-manifest-xml]**

```xml
<uses-permission android:name="android.permission.INTERNET"/>
<uses-permission
    android:name="android.permission.WRITE_EXTERNAL_STORAGE"
    android:maxSdkVersion="18"/>
<uses-permission android:name="android.permission.ACCESS_NETWORK_STATE"/>

<application>
    <activity
        android:name="com.vungle.publisher.FullScreenAdActivity"
        android:configChanges="keyboardHidden|orientation|screenSize"
        android:theme="@android:style/Theme.NoTitleBar.Fullscreen"/>
</application>
```

4. 在`proguard.pro`中添加下述内容

```
-keep class com.vungle.** { public *; }
-keep class javax.inject.*
-keepattributes *Annotation*
-keepattributes Signature
-keep class dagger.*
```


[global-gradle]: https://github.com/uc-union/union-ads-sdk-demo/blob/master/build.gradle#L22-L24
[app-gradle]: https://github.com/uc-union/union-ads-sdk-demo/blob/master/app/build.gradle#L55
[app-android-manifest-xml]: https://github.com/uc-union/union-ads-sdk-demo/blob/master/app/src/main/AndroidManifest.xml#L46-L50
