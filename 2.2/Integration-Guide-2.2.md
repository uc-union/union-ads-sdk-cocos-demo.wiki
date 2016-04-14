# Union Ad SDK Integration Guide for Developers (Cocos version）

***

#1.Environment Configuration

>Note:   
>1. AdSdk Library requires SDK 11 or above
>2. AndroidStudio has become the official IDE，cocos2dx sdk also provides AndroidStudio project. The following configurations are configurations for AndroidStudio. 

##1.1 Get SDK Project 
Union Ads SDK and Demo are released and hosted on github in the format of github project. All JNI-related codes and C++ codes are open, so that developers can build so. based on different CPU architecture. 
 
  1.clone SDK Project

```
  git clone https://github.com/uc-union/union-ads-sdk-cocos-sdk.git
```

  2.Add SDK project to your project.      
  
Modify settings.gradle
```
  include ':libsdk'
  project(':libsdk').projectDir = new File(settingsDir, 'sdk/sdk')
```
Add sdk project dependency to the build.gradle of your project   

```
  compile project(':libsdk');
```

##1.2 Android.mk Configuration

C++ source codes of the SDK lies in the src-cpp directory under the SDK project, public is the API interface, impl is the API implementation. 
Add the following content to your Android.mk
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
>Make sure your SDK_SRC_CPP_ROOT variable points to the direcotry corresponding with src-cpp in Union ads SDK.

Next, you can use `ndk-build` to build your so and run your cocos2d program via Android Studio.
Please refer to our sample project for more details, [https://github.com/uc-union/union-ads-sdk-cocos-demo](https://github.com/uc-union/union-ads-sdk-cocos-demo)。

##1.3 Aggregate third-party ad-network

Union Ads SDK supports the aggregation of Facebook & AdMob ads, developers can choose to aggregate one or more of them based on their needs.

- **[[Facebook Aggregation Guide]]**
- **[[AdMob Aggregation Guide]]**

#2. API Introduction

**Detailed API instructions please go to [[API Instructions-2.2]]**

##2.1 How to Use API

>Note: Use AdSDK::init(); before the app use AdSDK API to initialize AdSDK. Use during the initialization of the app.   

###2.1.1 Banner
Banner ad is provided to dvelopers in the form of Android View. Developers can set its placement and size with great flexibility. 
Examples for banner ad codes are listed below,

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
###2.1.2 Interstitial
Interstitial ad is displayed in the form of an inserted UI (half screen dialog box or full-screen UI). 
Examples for interstitial codes are listed below,
>Note: use InterstitialAd.show for onAdLoaded, otherwise ads cannot be displayed.    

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
###2.1.3Native Ad【Experimental functions are being developed, coming soon】
Native ads are the type of ads Ad SDK can offer, where developers enjoy the greatest flexibility. Ad SDK only returns the relevant sources of the ads to the developer, and developer himself would decide the placement, size and layout of the ads. When Native ads send out requests to designate the specific size for the ads using AdRequestCoverImageSize (the size of the image on the cover), the SDK would find the ads of the most suitable size.  
By default, Native ads will download image resources for the cover image (if any). If the developer makes no request for cover image when sending out a request (using AdRequestOption.requestExtraResource), Ad SDK will not download cover images, instead, users need to download on their own.    
Examples of native ad codes are as follows:   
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

