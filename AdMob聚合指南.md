### AdMob聚合指南

***

## 介绍

详见[Google AdMob官网](https://developers.google.com/admob/android/quick-start)

## 接入指南

### 下载Google Repository

SDK Manager

![SDK Manager](https://github.com/uc-union/union-ads-sdk-demo/wiki/sdk-google-repository.png)

在 Android SDK Manager 窗口中，选择 `Extras` 文件夹下的 `Google Repository`，然后按 **Install Packages（安装程序包）**并接受许可协议以开始下载。如果 **Install Packages（安装程序包）**按钮不能使用，请不要担心。这恰恰说明您已经拥有最新版本，因此无需在 SDK Manager 中进行任何操作。

### Android Studio (强烈推荐)

在`build.gradle`中添加`dependencies`依赖

```gradle
dependencies {
    compile 'com.google.android.gms:play-services-ads:8.4.0'
}
```
