## 环境配置

> 最低系统要求为**Android 14**。

### Eclipse

由于adcolony官网介绍的接入方式是Eclipse接入,故这里不再赘述.详见[Adcolony SDK集成指南](https://github.com/AdColony/AdColony-Android-SDK/wiki)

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
    compile 'com.jirbo.adcolony:adcolony-ads:2.3.5'
}
```

3. 在`AndroidManifest.xml`中添加下述内容,  详情请参考 **[AndroidManifest.xml][app-android-manifest-xml]**.

```xml
<uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE" />
<uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
<uses-permission android:name="android.permission.VIBRATE" />

<application
    android:hardwareAccelerated="true">
    <activity android:name="com.jirbo.adcolony.AdColonyOverlay"
        android:configChanges="keyboardHidden|orientation|screenSize"
        android:theme="@android:style/Theme.Translucent.NoTitleBar.Fullscreen" />
    <activity android:name="com.jirbo.adcolony.AdColonyFullscreen"
        android:configChanges="keyboardHidden|orientation|screenSize"
        android:theme="@android:style/Theme.Black.NoTitleBar.Fullscreen" />
    <activity android:name="com.jirbo.adcolony.AdColonyBrowser"
        android:configChanges="keyboardHidden|orientation|screenSize"
        android:theme="@android:style/Theme.Black.NoTitleBar.Fullscreen" />
</application>
```

4. 在`proguard.pro`中添加下述内容


```
-dontwarn com.immersion.** 
-dontnote com.immersion.** 
```


[global-gradle]: https://github.com/uc-union/union-ads-sdk-demo/blob/master/build.gradle#L22-L24
[app-gradle]: https://github.com/uc-union/union-ads-sdk-demo/blob/master/app/build.gradle#L57
[app-android-manifest-xml]: https://github.com/uc-union/union-ads-sdk-demo/blob/master/app/src/main/AndroidManifest.xml#L32-L45
