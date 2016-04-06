# Union广告SDK开发者接入文档(Cocos版） V2.1.x


#1.术语定义

|术语 / 定义|英文对应词|含义|
|---|---|---|
|开发者|App Developer	|应用开发者|
|广告提供商|AD Provider|广告提供商|
|渠道标识|Pub id|对应不同广告类型的标识.如使用banner、插屏广告，在设置渠道标识时就要设置对应类型的Pub id|

#2.功能简介
广告SDK 旨在帮助应用开发者简单，快捷的接入广告功能，应用开发者只需简单几步操作即可完成不同类型的广告接入。
目前广告SDK支持条幅广告（Banner)， 插屏广告(Interstitial Ad)以及原生广告(Native Ad)。

 - 条幅广告是以Android View的形式提供给应用开发者，开发者可以自定义其位置，大小。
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
project(':libsdk').projectDir = new File(settingsDir, 'sdk/android')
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
###4.2.2 Google Ad接入
 1. 在AndroidManifest.xml的Application标签中加入以下子标签：     
    
 ```xml
<meta-data
  android:name="com.google.android.gms.version"
  android:value="@integer/google_play_services_version" />
<activity
  android:name="com.google.android.gms.ads.AdActivity"
  android:configChanges="keyboard|keyboardHidden|orientation|
screenLayout|uiMode|screenSize|smallestScreenSize"
  android:theme="@android:style/Theme.Translucent" />
 ```     

 2. 在你的项目工程的build.gradle中加入google sdk依赖     
  
 ```gradle
compile 'com.google.android.gms:play-services-ads:8.1.0'
 ```     

 3. 在反混淆配置文件中加入            
     
 ```java
# For Google Play Services
-keep public class com.google.android.gms.ads.**{
   public *;
}
# For ads classes
-keep public class com.google.ads.**{
   public *;
}
 ```

###4.2.3 Facebook Ad接入   

1. 在AndroidManifest.xml的Application标签中加入以下子标签： 
            
 ```xml
<activity
  android:name="com.facebook.ads.InterstitialAdActivity"
  android:configChanges="keyboardHidden|orientation|screenSize" />
 ```

2. 在你的项目工程的build.gradle中加入facebook sdk依赖    

 ```gradle
compile 'com.facebook.android:audience-network-sdk:4.8.2'
compile 'com.android.support:support-v4:22.2.1'
 ```
>注意：广告SDK本次发布支持的是FaceBook广告SDK的4.8.2版本，在使用时，请不要下载其他版本替换。          
         
3. 在反混淆配置文件中加入    

 ```java
#For Facebook classes
-keep public class com.facebook.ads.**{
   public *;
}
 ```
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

#5. API接口说明

##5.1 API使用说明

>注意：必须在应用程序调用广告SDK的API之前通过调用AdSDK::init();初始化广告SDK，建议在应用程序初始化的时候。   

###5.1.1 条幅广告(Banner)
广告SDK以AndroidView的形式提供条幅广告，以方便应用开发者可以灵活的设置广告的位置和大小。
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
AdRequest& request =  AdRequest::newBuilder().pub("ssr@magicdimMediationBanner").build();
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
AdRequest& request =  AdRequest::newBuilder().pub("ssr@magicdimMediationInt").build();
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
AdRequest& request =  AdRequest::newBuilder().pub("ssr@magicdimMediationNative").build();
//请注意NativeAd 对象和NativeAdListener  对象的生命周期管理。
//NativeAd mNativeAd;
//NativeAdListener  mNativeAdListener;
mNativeAd.setListener(mNativeAdListener);
mNativeAd.load(request);
```
详细实现可参考Demo。
##5.2 API相关接口类及参数说明
###5.2.1 AdSDK
AdSDK是广告SDK的初始化控制类，主要用于对SDK的初始化。

主要接口及参数说明：
```cpp
public static void init()
```
**使用**：广告SDK的初始化函数，必须在其他广告API调用之前被调用，推荐在程序初始化的时候被调用。   

###5.2.2 AdRequest
AdRequest标识一个广告请求，可以通过AdRequest::Builder设置广告请求的参数并构建广告请求。
AdRequest.Builder主要接口及参数说明：
```cpp
AdRequest& build()
```
**使用**：构建AdRequest对象。   
**返回值**：返回一个全新构建的AdRequest对象的引用，在使用的时候每个广告请求应当构建一个全新的AdRequest对象。   

```cpp
Builder& pub(const std::string& pub)
```
**使用**：设置广告请求的pub.
**参数**：   
`pub`： 广告请求的pub。   
**返回值**：AdRequest::Builder实例对象的引用。   


```cpp
Builder& testDeviceId(const std::string& testDeviceId)
```
**使用**：设置测试用的deviceId.   
**参数**：   
`testDeviceId`： 通常是第三方广告SDK（facebook等）的测试请求参数，一般SDK会从Logcat输出相关testDeviceId的提示信息。   
**返回值**：AdRequest::Builder实例对象的引用。   

```cpp
Builder& withParams(const Params& param)
```
**使用**：设置广告请求的附加请求参数。该参数由额外的Param builder构建，比如NativeAdRequestParamBuilder（Native广告有额外的广告请求参数）。   
**参数**：   
`param`： 要请求的广告所需的附加参数。   
**返回值**：`AdRequest::Builder`实例对象的引用。   
###5.2.3 Ad
标识一个广告，可以通过一个AdRequest加载广告内容。虽然在使用中我们会使用它的子类Banner(条幅广告), Interstitial(插屏广告）, NativeAd（原生广告）， 但对外可见的接口只是Ad中的接口，所以这里只介绍Ad中的接口。

主要接口及参数说明：
```cpp
void setListener(AdListener* listener)
```
**使用**：设置广告事件监听器，用来监听广告加载的状态，广告是否被点击或打开等。   
**参数**：   
`adListener`： 广告加载监听器，listener的生命周期由调用者管理。   

```cpp
void load(const AdRequest& request)
```
**使用**：开始加载广告。   
**参数**：   
`adRequest`： 广告请求对象，包含着广告请求的参数，使用AdRequest::Builder构建。   

```cpp
void stopLoading()
```
**使用**：停止广告加载。   

###5.2.4 AdListener
广告事件监听器，监听广告加载的过程和结果，比如广告加载是否成功，广告是否被点击等。

主要接口及参数说明：
```cpp
void onLoaded()
```
**使用**：广告被成功加载。   

```cpp
void onClosed()
```
**使用**：广告被关闭。   

```cpp
void onOpened()
```
**使用**：广告被打开。   

```cpp
void onClicked()
```
**使用**：广告被点击。   

```cpp
void onError(const AdError& error)
```
**使用**：广告加载出错。   
**参数**：   
`error`： 广告出错信息   
###5.2.5 AdError
广告出错的错误信息。包括错误码和详细的错误信息。
主要错误码如下：

|错误码|对应值|含义|
|-----|------|---|
|ERROR_CODE_NETWORK_ERROR|1000|网络错误|
|ERROR_CODE_NO_FILL|1001|没有匹配的广告|
|ERROR_CODE_INTERNAL_ERROR|1002|内部错误|
|ERROR_CODE_SERVER_ERROR|1003|服务器错误|
|ERROR_CODE_REMOTE_CLOSED|1004|远端被关闭|
```cpp
int getErrorCode() const
```
**使用**：获取错误码，错误码如上表所述   
**返回值**：错误码。   

```cpp
const std::string& getErrorMsg() const
```
**使用**：获取错误详细信息。   
**返回值**：详细错误信息。   

###5.2.6 Banner
条幅广告。
主要接口及参数说明（其他接口见5.2.3)：
```cpp
void setShowRect(int x, int y, int w, int h)
```
**使用**：设置banner的显示区域，注意这里需要开发者做坐标转换。   
**参数**：   
`x`： banner的显示区域的左上角x坐标，坐标以像素为单位。   
`y`： banner的显示区域的左上角y坐标，坐标以像素为单位。   
`w`： banner的显示区域的宽度，坐标以像素为单位。   
`h`： banner的显示区域的高度，坐标以像素为单位。   

```cpp
void show()
```
**使用**：显示广告，在广告加载成功之后调用。   

###5.2.7 InterstitialAd
插屏广告。

主要接口及参数说明（其他接口见5.2.3)：
```cpp
void show()
```
**使用**：显示广告，在广告加载成功之后调用。   

###5.2.8 NativeAd
原生广告。原生广告成功获取之后会返回给用户，主要包括四个部分：标题，广告详细描述，图标地址和封面大图地址。用户在广告成功加载之后可以通过以下接口获取相关信息。

主要接口及参数说明：（其他接口见5.2.3)：
```cpp
const std::string& getTitle() const
```
**使用**：获取原生广告的标题。   
**返回值**：原生广告的标题。   

```cpp
const std::string& getDescription() const
```
**使用**：获取原生广告的广告详细描述信息。   
**返回值**：原生广告的广告详细描述信息。   

```cpp
const std::string& getIconUrl() const
```
**使用**：获取原生广告图标地址。   
**返回值**：原生广告图标地址。   

```cpp
const std::string& getCoverUrl() const
```
**使用**：获取原生广告的封面大图地址。   
**返回值**：原生广告的封面大图地址。   

###5.2.9 NativeAdRequestBuilder
Native广告请求参数Builder，用于组装Native广告请求除了通用参数（pub, testDeviceId)之外的参数,通过AdRequestOption::newNativeBuilder构建。

主要接口及参数说明：

```cpp
NativeAdRequestBuilder& requestExternalResource(bool switcher)
```
**使用**：只用于原生广告， 设置是否需要请求大图资源，对于自定义的广告位，如果小图标和文字足够，则没有必要浪费资源去请求大图资源，则可设置此标志位为false, 默认为true.   
**参数**：   
`switcher`:是否请求大图资源。   

```cpp
NativeAdRequestBuilder& requestCoverImageSize(int width, int height)
```
**使用**：只用设置请求封面大图的最佳尺寸。   
**参数**：   
`width`:宽度,像素为单位。   
`height`:高度,像素为单位。   
#6.打包发布

##6.1 打包前检查
请检查是否已经按文档的步骤嵌入了广告SDK，包括AndroidManifest.xml的配置、初始化接口的调用、各个广告接口的使用以及是否正确使用对应广告类型的渠道ID。
##6.2 测试

###6.2.1测试注意事项	
广告SDK目前支持Facebook, Google和U盟三个源的广告，并根据一定策略选择广告并返回给用户进行展示。如果要展示相应源的广告，除了在广告SDK后台需要配置之外，客户端测试设备也需要满足如下测试条件：

Google广告测试：安装最新版本google-play-service。   
Facebook广告测试：安装最新版facebook并登录。   
###6.2.2测试方法
打开手机网络（WIFI或移动网络），并在手机上运行测试是否可以正常获取广告。
如果正确的获取到广告，则会展示如下广告内容（Native广告的展现样式依开发者自定义为准）：
1　条幅广告示例：      
![条幅广告示例](https://github.com/uc-union/union-ads-sdk-demo/wiki/banner.png)   
2　插屏广告示例：      
![插屏广告示例](https://github.com/uc-union/union-ads-sdk-demo/wiki/interstitial.png)    
3　原生广告示例：    
![原生广告示例](https://github.com/uc-union/union-ads-sdk-demo/wiki/native.png)    
#7.常见问题

##7.1 环境配置问题

###7.1.1 广告SDK使用哪种字符编码
广告SDK使用UTF-8字符编码,在嵌入广告以及导入示例程序的时候请使用UTF-8编程环境，否则会出现乱码情况。   
###7.1.2 广告SDK兼容Android系统SDK的哪些版本
广告Android SDK兼容Android 系统API Level 11及以上版本SDK.   
###7.1.3 渠道ID错误使用
如果在展示广告时，使用错误的pub id，显示的广告会异常。出现该情况时，请检查展示广告使用的pub id是否正确。例如，使用banner、插屏广告，展示广告时需要使用两个不同的pub id，以区分不同类型的广告。   
###7.1.4 全新安装首次启动崩溃
在部分6.0设备上，全新安装首次启动会出现启动崩溃的状况，这是Android系统的一个bug,该bug的表现是Application.onCreate未被调用，导致广告SDK核心初始化流程未被调用，从而引起崩溃。   
后续版本中SDK会在内部增加对该问题的处理， 对于开发者来说，一个解决方案是**在AndroidManifest.xml中将Application的allowbackup属性设置为false**。   
关于相关该bug的部分讨论见：
[https://code.google.com/p/android-developer-preview/issues/detail?id=2965](https://code.google.com/p/android-developer-preview/issues/detail?id=2965)
##7.2 联系我们

如果您在使用广告Android SDK 的过程中遇到了问题，或者对于SDK有任何宝贵的改进意见，欢迎联系我们的企业客服，我们将竭诚为您服务。
