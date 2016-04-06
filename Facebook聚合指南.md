### Facebook聚合指南

***

## 介绍

详见[Facebook官网](https://developers.facebook.com/docs/audience-network)

## 接入指南

### Android Studio (强烈推荐)

在`build.gradle`中加入`repositories`信息

```gradle
repositories {
    mavenCentral()
}
```

> 注意：对于中国境内的开发者，如果连接官方maven的速度较慢，可以考虑使用国内的镜像资源，如 [开源中国Maven库](http://maven.oschina.net/help.html)

添加`dependencies`依赖

```gradle
dependencies {
    'com.facebook.android:audience-network-sdk:4.+'
}
```
如需接入插屏广告，还需在`AndroidManifest.xml`的`<application>`标签中添加下述内容
```xml
    <activity android:name="com.facebook.ads.InterstitialAdActivity"
        android:configChanges="keyboardHidden|orientation|screenSize" />
```
