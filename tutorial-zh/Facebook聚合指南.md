## 介绍

详见[Facebook官网](https://developers.facebook.com/docs/audience-network)

## 接入指南

### Android Studio / Gradle (强烈推荐)

在`build.gradle`中的project配置中加入`repositories`信息，可以参考 **[build.gradle][global-gradle]** 的**第26行**


```gradle
repositories {
    mavenCentral()
}
```

> 注意：对于中国境内的开发者，如果连接官方maven的速度较慢，可以考虑使用国内的镜像资源，如 [开源中国Maven库](http://maven.oschina.net/help.html)

添加`dependencies`依赖（通常是在`app/build.gradle`中定义），可以参考 **[app/build.gradle][app-gradle]** 的**第47行**


```gradle
dependencies {
    'com.facebook.android:audience-network-sdk:4.+'
}
```

还需要在`AndroidManifest.xml`中添加下述内容，可以参考 **[AndroidManifest.xml][app-android-manifest-xml]** 的**第20行**

```xml
<application android:label="@string/app_name">
    ...
    <activity android:name="com.facebook.ads.InterstitialAdActivity"
        android:configChanges="keyboardHidden|orientation|screenSize" />
</application>
```

### Eclipse

> 注意: 如果开发者是使用Android Studio，可以跳过本节

需要从Facebook官网的[下载页面](https://developers.facebook.com/docs/android/downloads#direct-downloads)下载对应的SDK

> 注意：新版的Facebook SDK均采用aar格式

把`AudienceNetwork.aar`在本地解压，得到如下目录结构

```
AudienceNetwork.aar
    |--(目录)
    |--AndroidManifest.xml
    |--proguard.txt
    |--classes.jar
```

并按照下述步骤操作:

1. 将`classes.jar`改名并放到`libs`目录中

2. 将`proguard.txt`的内容合并到应用开发者自己工程的`proguard.pro`中

3. 在`AndroidManifest.xml`中添加下述内容

    ```xml
    <!-- Include required permissions -->
    <uses-permission android:name="android.permission.INTERNET"/>
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE"/>
    
    <application android:label="@string/app_name">
        ...
        <activity android:name="com.facebook.ads.InterstitialAdActivity"
            android:configChanges="keyboardHidden|orientation|screenSize" />
    </application>
    ```

## 测试

### 展示测试广告

Facebook有提供测试用的广告，当在模拟器上运行时，将默认展示测试广告;要在设备上启动测试广告，只需在广告请求加上`HASH_ID`，代码如下:

```java
AdRequest request =
    AdRequest.newBuilder().testDeviceId("YOUR_HASH_ID").put("YOUR_PUB").build();
```

其中`YOUR_HASH_ID`可以在设备首次加载广告时，在日志中获取，如下图:

![facebook-test-device-id](https://github.com/uc-union/union-ads-sdk-demo/wiki/facebook-test-device-id.png)

### 测试广告截图

如果一切顺利，测试广告会如下面截图所示:

* 横幅广告

    ![facebook-test-banner-example](https://github.com/uc-union/union-ads-sdk-demo/wiki/facebook-test-banner-example.png)

* 插屏广告

    ![facebook-test-interstitial-example](https://github.com/uc-union/union-ads-sdk-demo/wiki/facebook-test-interstitial-example.png)

## 后续步骤

- 查看 [[AdMob聚合指南]] 以了解AdMob聚合

- 查看 [[SDK初始化]] 开始SDK接入


[global-gradle]: https://github.com/uc-union/union-ads-sdk-demo/blob/master/build.gradle#L26
[app-gradle]: https://github.com/uc-union/union-ads-sdk-demo/blob/master/app/build.gradle#L47
[app-android-manifest-xml]: https://github.com/uc-union/union-ads-sdk-demo/blob/master/app/src/main/AndroidManifest.xml#L20
