## Introduction

For more details please go to [Facebook website](https://developers.facebook.com/docs/audience-network)

## Integration Guide

### Android Studio / Gradle (Highly recommended)

Add the following `repositories` info to project section of `build.gradle` file, more details in **[build.gradle][global-gradle] line 26**.

```gradle
repositories {
    mavenCentral()
}
```

Add `dependencies` dependency (usually defined in `app/build.gradle`), more details in **[app/build.gradle][app-gradle] line 47**

```gradle
dependencies {
    'com.facebook.android:audience-network-sdk:4.+'
}
```

Add the following contents to `AndroidManifest.xml`, more details in **[AndroidManifest.xml][app-android-manifest-xml] line 20**.

```xml
<application android:label="@string/app_name">
    ...
    <activity android:name="com.facebook.ads.InterstitialAdActivity"
        android:configChanges="keyboardHidden|orientation|screenSize" />
</application>
```

### Eclipse

> Note： If you use Android Studio，you can skip this section.

Download the corresponding SDK from official Facebook site [Download Page](https://developers.facebook.com/docs/android/downloads#direct-downloads)

> Note：New Facebook SDK uses aar format

Decompress `AudienceNetwork.aar` locally, you will get the following directory structure.

```
AudienceNetwork.aar
    |--(Directories)
    |--AndroidManifest.xml
    |--proguard.txt
    |--classes.jar
```

Follow the steps below:

1. Rename `classes.jar` and put it in the `libs` directory

2. Merge the content of `proguard.txt` into `proguard.pro` of the developer's project.

3. Add the following content to `AndroidManifest.xml`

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

## Test

### Showing Test Ads

When running on the simulator, test ads will be shown by default. To enable test ads on a device, add the `HASH_ID` before loading an ad:

```java
AdRequest request =
    AdRequest.newBuilder().testDeviceId("YOUR_HASH_ID").put("YOUR_PUB").build();
```

`YOUR_HASH_ID` is printed to the logcat when you first make a request to load an ad on a device. Example:

![facebook-test-device-id](https://github.com/uc-union/union-ads-sdk-demo/wiki/facebook-test-device-id.png)

### Snapshot For Test Ads

Once you load an ad with **test device id**, you should see something like this:

* Banner

    ![facebook-test-banner-example](https://github.com/uc-union/union-ads-sdk-demo/wiki/facebook-test-banner-example.png)

* Interstitial

    ![facebook-test-interstitial-example](https://github.com/uc-union/union-ads-sdk-demo/wiki/facebook-test-interstitial-example.png)

## Next Steps

- See [[AdMob Mediation Guide]] to know about integration of AdMob.

- Follow our guide on [[Initialize SDK]] to start sdk integration.


[global-gradle]: https://github.com/uc-union/union-ads-sdk-demo/blob/master/build.gradle#L26
[app-gradle]: https://github.com/uc-union/union-ads-sdk-demo/blob/master/app/build.gradle#L47
[app-android-manifest-xml]: https://github.com/uc-union/union-ads-sdk-demo/blob/master/app/src/main/AndroidManifest.xml#L20
