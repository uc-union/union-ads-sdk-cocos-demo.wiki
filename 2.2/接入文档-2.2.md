# Union广告SDK开发者接入文档(Cocos版）


#1.术语定义

|术语 / 定义|英文对应词|含义|
|---|---|---|
|开发者|App Developer	|应用开发者|
|广告提供商|AD Provider|广告提供商|
|广告位标识|Pub id|对应不同广告类型的标识.如使用banner、插屏广告，在设置广告位标识时就要设置对应类型的Pub id|

#2.功能简介
广告SDK 旨在帮助应用开发者简单，快捷的接入广告功能，应用开发者只需简单几步操作即可完成不同类型的广告接入。
目前广告SDK支持条幅广告（Banner)， 插屏广告(Interstitial Ad)以及原生广告(Native Ad)。

 - 条幅广告是以Android `View`的形式提供给应用开发者，开发者可以自定义其位置，大小。
 - 插屏广告是以插入型UI（半屏对话框或者全屏UI）的形式展现，用户需要完成该UI的交互之后才能回到应用界面。
 - 原生广告则是将广告素材（文字，图片等）提供给应用开发者，由开发者自定义其展现形式的广告。

#3.总体接入流程
如下为广告SDK接入开发流程，请严格按照流程接入。
![接入流程图](https://github.com/uc-union/union-ads-sdk-demo/wiki/jieru-sequence.png)

#4.环境配置

>注意:   
>1. AdSdk Library要求11 及以上SDK。   
>2. AndroidStudio已然成为官方IDE，cocos2dx sdk也提供了AndroidStudio的工程，所以以下配置均是针对AndroidStudio的配置。

##4.1 SDK工程获取
Union Ads SDK以及Demo以github工程的方式发布并托管在github上，所有JNI相关代码及C++代码全部开源，以方便开发者构建不同CPU架构的so. 

 1. clone SDK工程     
```
  git clone https://github.com/uc-union/union-ads-sdk-cocos-sdk.git
```

 2. 将sdk工程加入到你的项目工程中。     
  
修改settings.gradle
```
  include ':libsdk'
  project(':libsdk').projectDir = new File(settingsDir, 'sdk/sdk')
```
在你的项目工程的build.gradle中添加sdk工程依赖    

```
  compile project(':libsdk');
```
##4.2 工程配置
目前Union广告SDK支持Facebook, Google和Union三个广告网络，开发者可以选择性的接入其中的一个或多个。
###4.2.1 Union Ad接入    
     
 1. AndroidManifest.xml加入以下权限设置     

 ```xml
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.READ_PHONE_STATE" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
    <uses-permission android:name="android.permission.ACCESS_WIFI_STATE" />
 ```

 2. 在反混淆配置文件中加入

```java
-keep public class au.gp.** { *; }
-dontwarn com.ucweb.union.**
-keep class com.ucweb.union.** { *; }
```
## 4.2.2 聚合第三方广告网络

Union广告SDK支持聚合Facebook和AdMob的广告,开发者可根据自己的需求选择聚合其中的一个或多个。

- **[[Facebook聚合指南]]**
- **[[AdMob聚合指南]]**

# 5. 广告API接入说明

**详细的API说明详见 [[API说明-2.2]]**

##4.3 Android.mk配置
SDK的C++源码位于SDK工程下的src-cpp目录，其中public为API接口，impl为API实现。
你需要在你的Android.mk中加入：
```
########################     sdk config      #################
SDK_SRC_CPP_ROOT := $(LOCAL_PATH)/../../sdk/src-cpp

LOCAL_C_INCLUDES += $(SDK_SRC_CPP_ROOT)/public \
                    $(SDK_SRC_CPP_ROOT)/

LOCAL_SRC_FILES +=  $(SDK_SRC_CPP_ROOT)/impl/AdListenerProxy.cpp \
                    $(SDK_SRC_CPP_ROOT)/impl/AdRequest.cpp \
                    $(SDK_SRC_CPP_ROOT)/impl/AdSDK.cpp \
                    $(SDK_SRC_CPP_ROOT)/impl/Banner.cpp \
                    $(SDK_SRC_CPP_ROOT)/impl/Interstitial.cpp \
                    $(SDK_SRC_CPP_ROOT)/impl/NativeAd.cpp \
                    $(SDK_SRC_CPP_ROOT)/impl/JNICommon.cpp \
                    $(SDK_SRC_CPP_ROOT)/impl/NativeAdRequestParamBuilder.cpp \
#------------------------------------------------------------
```
>注意确保你的SDK_SRC_CPP_ROOT变量指向Union ads SDK中src-cpp对应的目录。      

接下来，你就可以使用`ndk-build`构建你的so并通过Android Studio运行你的cocos2d程序了。
以上步骤，也可参考我们的示例工程[https://github.com/uc-union/union-ads-sdk-cocos-demo](https://github.com/uc-union/union-ads-sdk-cocos-demo)。

#5. 广告API接入说明

##5.1 API使用说明

>注意：必须在应用程序调用广告SDK的API之前通过调用`AdSDK::init()`初始化广告SDK，建议在应用程序初始化的时候。   

###5.1.1 条幅广告(Banner)
广告SDK以Android `View` 的形式提供条幅广告，以方便应用开发者可以灵活的设置广告的位置和大小。
条幅广告的使用代码示例如下：

```cpp
class BannerAdListener : public AdListener
{public:
    BannerAdListener(Banner& banner) : mBanner(banner){}
    virtual ~BannerAdListener(){}
    virtual void onLoaded() override{}
    virtual void onClosed() override{}
    virtual void onOpened() override{}
    virtual void onClicked() override{}
   virtual void onError(const AdError& error) override{}
private:
    Banner& mBanner;
};
AdRequest& request =  AdRequest::newBuilder().pub("ssr@debugbanner").build();
//Banner mBanner; (注意Banner的生命周期管理，具体使用可参考Demo)
mBanner.setShowRect(x, y, w, h);
mBanner.setListener(mBannerAdListener);// BannerAdListener mBannerAdListener;
mBanner.load(request);
mBanner.show();
```
###5.1.2 插屏广告(Interstitial)
广告SDK以弹出对话框获或全屏UI的形式提供插屏广告。
插屏广告的使用代码示例如下：   
>注意：在onAdLoaded的时候要调用广告InterstitialAd的show方法，否则广告不会展示。      

```cpp
class InterstitialAdListener : public AdListener
{public:
    InterstitialAdListener(Interstitial& interstitial) : mInterstitial(interstitial){}
    virtual ~InterstitialAdListener(){}
    virtual void onLoaded() override{
        mInterstitial.show();
    }
    virtual void onClosed()  override{}
    virtual void onOpened() override{}
    virtual void onClicked() override{}
   virtual void onError(const AdError& error)  override{}
private:
    Interstitial& mInterstitial;
};
AdRequest& request =  AdRequest::newBuilder().pub("ssr@debuginterstitial").build();
//请注意Interstitial 对象和InterstitialAdListener对象的生命周期管理。
//Interstitial mInterstitial;
//InterstitialAdListener  mInterstitialAdListener;
mInterstitial.setListener(mInterstitialAdListener);
mInterstitial.load(request);
```
###5.1.3 原生广告(Native Ad)【实验性功能，未开放使用，请期待】
原生广告是广告SDK提供的可定制性最强的广告，广告SDK只将广告相关的资源返回给应用开发者，由应用开发者自定义其位置，大小和排版。需要注意的是，由于广告SDK内部需要处理一些广告相关的事件，需要应用开发者 将最终展现广告的View与原生广告关联起来。   
原生广告在发起请求的时候如果指定广告的大小（广告封面大图的大小），广告SDK会找出与该尺寸最匹配的广告返回。   
原生广告的使用代码示例如下：   
```cpp
class NativeAdListener : public AdListener
{public:
    NativeAdListener(NativeAd& nativeAd) : mNativeAd(nativeAd){}
    virtual ~NativeAdListener(){}
    virtual void onLoaded() override{
        LOGD("NativeAdListener:%s", mNativeAd.getTitle().c_str());
        LOGD("NativeAdListener:%s", mNativeAd.getDescription().c_str());
        LOGD("NativeAdListener:%s", mNativeAd.getIconUrl().c_str());
        LOGD("NativeAdListener:%s", mNativeAd.getCoverUrl().c_str());
    }
    virtual void onClosed()  override{}
    virtual void onOpened() override{}
    virtual void onClicked() override{}
   virtual void onError(const AdError& error)  override{}
private:
   NativeAd& mNativeAd;
};
AdRequest& request =  AdRequest::newBuilder().pub("ssr@debugnative").build();
//请注意NativeAd 对象和NativeAdListener  对象的生命周期管理。
//NativeAd mNativeAd;
//NativeAdListener  mNativeAdListener;
mNativeAd.setListener(mNativeAdListener);
mNativeAd.load(request);
```
详细实现可参考[Demo](https://github.com/uc-union/union-ads-sdk-cocos-demo/blob/master/demo/jni/src/DemoScene.cpp)。

